# 0030: CloudFront in front of the server, for a name every network can reach

Date: 11 Dec 2026. Status: accepted (Florin, 11 Dec 2026: "fix it quickly, I don't want to buy domains").

## Context

The server's only address is `<ip>.sslip.io` (no domain bought, ADR 0009). On Florin's laptop the local DNS answers
every `*.sslip.io` name with another host that shows a self-signed certificate, so Claude Code and scripts there
cannot reach the server. claude.ai connectors are not hit: they connect from Anthropic's cloud.

## Decision

```mermaid
flowchart LR
    c["Claude Code, scripts<br/>https://&lt;id&gt;.cloudfront.net/mcp/..."] --> cf["CloudFront<br/>no cache, all methods,<br/>all headers but Host"]
    cf -->|"HTTPS to &lt;ip&gt;.sslip.io"| s["Caddy on the server"]
    a["claude.ai connectors<br/>https://&lt;ip&gt;.sslip.io/mcp/..."] --> s
```

- One `AWS::CloudFront::Distribution` in the `builders-lab-prod` stack (`deploy/cloudformation/server.yaml`,
  output `CdnDomain`). Same paths and keys as the direct address.
- Caching off (managed CachingDisabled); every viewer header except Host, every query string and cookie go to the
  server (managed AllViewerExceptHostHeader). Origin read timeout 60 s.
- CloudFront reaches the server by its sslip.io name over HTTPS: the server's Let's Encrypt certificate is for that
  name, and CloudFront uses public DNS.
- The direct sslip.io address keeps working. Connectors may use either.

## Options considered

- **Buy a domain:** cleanest, but Florin does not want one now.
- **A hosts-file line on the laptop:** free and quick, but fixes one machine only and needs an admin shell.
- **Use the EC2 public DNS name as origin:** no certificate matches it, so CloudFront would refuse HTTPS.

## Consequences

- Through CloudFront, the server sees CloudFront's address, not the caller's. Per-IP rate limits and IP blocks
  (ADR 0007) then apply to CloudFront edge addresses that many callers share (parking lot S182).
- A request longer than 60 s without a byte back is cut by CloudFront.
- Cost: inside CloudFront's free tier at today's use.
