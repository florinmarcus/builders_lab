# Construction AI products by workflow step, and gaps for small UK firms

Checked 28 Nov 2026. Extends `research/market/existing-solutions.md` and `research/reports/Builder AI tools trust check.md`. Tools and prices already listed there (StructureGPT, BuildingRegs.app, Struck, Tradify, Powered Now, Fergus, ServiceM8, Jobber, Procore, RAMS tools, UK AI quoting apps) are not repeated, only extended.

Method note: findings come from web search results. Most were read as search summaries, not full pages, so details should be re-checked on the linked page before they go into a deck. Most product claims are vendor claims. Prices are as shown at the source; currency kept as given. "Guess" marks my own inference.

## Which construction AI startups raised money 2024-2026, and for which workflow step?

### Takeaway
The big money in 2025-2026 went to US and Israeli tools for document search over large projects (Trunk Tools), takeoff (Attentive.ai, Togal), contract risk (Document Crunch, bought by Trimble for about $250M) and progress tracking (Buildots). They target mid-size and large contractors. The UK seeds we found in rules, contracts and tenders are small, mostly self-funded-looking tools at £20 to £150 a month, with no disclosed funding.

### Cited Findings
**Funded rounds and exits (2025-2026)**
- Trunk Tools (US, document Q&A over project documents, moving into "workflow agents"): $40M Series B, 24 Jul 2025, led by Insight Partners; valued at $325M; about $70M raised in total — [Construction Industry AI](https://www.constructionindustry.ai/funding/trunk-tools-40m-series-b-insight-partners/); [CNBC](https://www.cnbc.com/2025/08/01/trunk-tools-ai-reduce-construction-error-waste.html); [RuntimeWire](https://runtimewire.com/article/trunk-tools-sarah-buchner-construction-ai-agents)
- Attentive.ai (takeoff automation): $30.5M Series B, Nov 2025, led by Insight Partners; $48M total — [Tech Funding News](https://techfundingnews.com/attentive-ai-raises-30m-ai-construction-takeoffs/)
- Document Crunch (contract and spec risk review): Trimble agreed to buy it on 2 Apr 2026 and closed on 4 Apr 2026 for $246.4M (an earlier filing said about $250M). It now sits inside Trimble Construction One — [Trimble investor news](https://investor.trimble.com/news/news-details/2026/Trimble-to-Acquire-Document-Crunch-to-Add-AI-Powered-Risk-Management-and-Document-Compliance-to-Trimble-Construction-One-Project-Delivery-Ecosystem/default.aspx); [Trimble 10-Q](https://www.sec.gov/Archives/edgar/data/0000864749/000086474926000121/trmb-20261002.htm)
- Buildots (progress tracking from site video; European HQ in London; UK clients include Wates, Sir Robert McAlpine, Kier, Multiplex): $45M Series D, 29 May 2025, $166M total — [TechCrunch](https://techcrunch.com/2025/05/29/buildots-raises-45m-to-help-companies-track-construction-progress/); [Jewish News](https://www.jewishnews.co.uk/buildots-raises-130m-to-expand-construction-ai/)
- Disperse (London, progress tracking): raised $16M in 2022; bought by OpenSpace on 28 Oct 2025, terms not disclosed — [TechCrunch 2022](https://techcrunch.com/2022/09/25/disperse-which-brings-ai-fuelled-data-to-construction-projects-raises-16m); [Construction Dive](https://www.constructiondive.com/news/openspace-acquires-disperse-contech-merger/804410/)
- Parspec (US, procurement: product selection, pricing, quoting, submittals): $20M Series A, about April 2025 — [Crunchbase News](https://news.crunchbase.com/ai/construction-supply-chain-startup-parspec/)
- Procore (platform): Agent Builder and RFI Creation Agent announced at Groundbreak, Oct 2025 — [Procore press](https://www.procore.com/press/procore-advances-the-future-of-construction-with-new-ai-innovations)

**UK tools with no disclosed funding**
- Planda (UK planning applications; "Ava" checks applications before they are sent): founded 2023, partnered with Idox on 3 Nov 2025; no public funding data. Several unrelated firms share the name — [Caplight](https://www.caplight.com/company/planda-co); [Digital Planning Directory](https://digitalplanningdirectory.org/providers/planda/)
- Truelens (OptimaBI, with Cast): checks Gateway 2 submissions against building regulations and Building Safety Regulator (BSR) expectations; vendor claims a 73% cut in checking time — [Construction Management](https://constructionmanagement.co.uk/ai-tool-cuts-time-spent-checking-gateway-2-submissions/)
- A search for UK contech AI seed rounds in 2026 found none; the London seed rounds it found were in other sectors — [UKTN, 21 Aug 2026](https://www.uktech.news/funding/uk-tech-funding-roundup-this-weeks-deals-from-callosum-to-economad-20260821)

### Inferences
- Pattern (guess): investors fund document AI where one project holds thousands of documents and a mistake costs millions. That is mid-size and large contractors. Small UK builders have few documents per job but many small risks (payment notices, CDM, building control), and nobody funded is aiming at them.
- Exits go to platforms (Trimble, OpenSpace, Procore buying Datagrid, already noted in background). Standalone point tools get absorbed, and the AI then sits behind enterprise pricing.

### Gaps
- No funding found for Togal, Kojo, Part3, Bild, Inkpen, "PlanningGPT" (not found at all), Archistar 2024-2026, Struck, StructureGPT. Crunchbase and Sifted pages were not read.
- No reliable UK contech funding tracker for 2026 was found.

## Product map by workflow step (price, customer size, UK presence, what it does not do)

### Takeaway
Every step has some AI tool now, but the affordable ones (under £50 a month) are thin, new and unproven, and most serious tools are priced for mid-size firms or HRB projects. The steps with the weakest small-firm offer are document control across one job's emails and files, handover and golden-thread packs for ordinary (non-HRB) work, building control for small domestic jobs, materials procurement, and subcontractor vetting.

### Cited Findings

**1. Finding work: leads and tenders**
- Barbour ABI: no price list; its own ROI page says subscriptions "range from £4k"; other estimates say £10K to £25K a year; 12-month initial term, then rolling — [SiteLens](https://sitelens.co.uk/insights/glenigan-vs-barbour-abi/); [SiteLens ABI](https://sitelens.co.uk/insights/abi-construction-leads/)
- Glenigan: estimates of £5K to £10K or £8K to £20K a year, quote only — [SiteLens](https://sitelens.co.uk/insights/glenigan-vs-barbour-abi/); [LeadLinka](https://leadlinka.co.uk/pages/glenigan-vs-barbour-abi.html)
- Both are described as built for firms with a business development team; cheaper self-serve planning data is offered from about £29 a month (competitor's claim) — [SiteLens tools compared](https://sitelens.co.uk/insights/planning-data-tools-compared/); [Bizmentor](https://bizmentor.uk/blog/glenigan-vs-barbour-abi-vs-find-a-tender/)
- AI bid writing for UK SMEs: TenderDraft from £49/month, £99 Professional; AutoTender.ai from £79/month (lists construction); AI Tender Writer free tier, Pro £149/month (another guide gives £29/£79/£249, a conflict) — [TenderDraft](https://tenderdraft.overpass.co.uk/); [AutoTender](https://autotender.ai/uk); [AI Tender Writer](https://aitenderwriter.com/resources/comparisons/bid-writing-software); [Frntir](https://frntir.ai/guides/free-ai-bid-writing-tools-uk)
- Does not do: the bid tools write answers; they do not find small private work (extensions, refurbs) from planning data. Planning-lead tools find work but do not judge fit. (Our project's own planning connector sits here.)

**2. Estimating and takeoff**
- Togal.AI: self-serve Growth plan $299 per user/month billed yearly; custom plan for 4+ users — [Skill Mammoth](https://skillmammoth.com/blog/togal-ai-review)
- Kreo: Essential $100, Pro $175, Business $250 per user/month billed yearly (Nov 2026); older "$35" figure looks outdated — [Matrak](https://matrak.com/blog/best-ai-takeoff-software/)
- Bluebeam Max: $590 per user/year introductory; standard price not published — [nCored](https://ncored.com/blog/bluebeam-max-explained.html); [Matrak](https://matrak.com/blog/best-ai-takeoff-software/)
- UK AI quoting with merchant prices: Trade Price says it sends material lists to 120+ UK merchants (Travis Perkins, Wickes, Jewson, Toolstation), free to start; Sleepless Tradesman claims live UK supplier prices — [At Trade Price](https://attradeprice.co.uk/); [Sleepless Tradesman](https://sleeplesstradesman.com/features/material-prices)
- Does not do: takeoff tools measure drawings; small builders often price from a site visit and photos, not CAD drawings. Takeoff prices ($100 to $300 a user a month) are above small-firm anchors (guess based on the £25 to £45 trades-app range in background).

**3. Specification and product checking (architects)**
- NBS Chorus: three tiers (Standard, Pro, Premium), price not published, quote only — [G2](https://www.g2.com/products/nbs-chorus/pricing); [NBS plans](https://www.thenbs.com/products/nbs-chorus/plans-features)
- NBS Source: free product database with natural-language search, 30,000+ products; "Add a Spec" copies data into specs — [NBS press](https://www.thenbs.com/about-nbs/press-releases/nbs-source-the-future-of-construction-product-information); [NBS manufacturers](https://manufacturers.thenbs.com/products/nbs-source)
- No AI spec-checking feature in NBS Source was found in 2026 announcements (search only) — [NBS Source](https://source.thenbs.com/en?search=single)
- Does not do: check that what the builder actually bought matches the spec, or flag substitutions. No small-builder tool found for "is this product OK for this use under the Approved Documents".

**4. Compliance and regulations**
- UpCodes: US codes only; AI Copilot; AI Plan Review for Enterprise since June 2026; no UK or Approved Documents coverage found — [Nomic](https://www.nomic.ai/compare/upcodes-alternatives); [YesPress](https://yespress.io/scott-reynolds)
- Archistar: AI PreCheck runs in Canada, US and Australia; no UK launch found — [Foundamental](https://www.foundamental.com/perspectives/tdb-30-07-2025)
- InspectMind AI: reviews drawings against British Standards, Eurocodes and local rules; aimed at professionals — [InspectMind](https://www.inspectmind.ai/locations/uk-european-plan-check)
- UK rules chatbots (StructureGPT £0 to £69 etc.) are in background. All are English-only and architect or designer led.

**5. Building control submissions**
- Truelens and AEC Foundry check Gateway 2 applications for higher-risk buildings (HRBs). AEC Foundry says its review does not make an application compliant or predict the regulator's decision — [Construction Management](https://constructionmanagement.co.uk/ai-tool-cuts-time-spent-checking-gateway-2-submissions/); [AEC Foundry](https://www.aecfoundry.com/workflows/gateway-2-readiness-review)
- Applywell prepares planning permission applications; says building regulations are separate (Full Plans or Building Notice) — [Applywell](https://applywell.co.uk/)
- No AI tool was found that prepares or checks a Full Plans or Building Notice pack for a small domestic job — [search summary; councils such as Calderdale explain the routes](https://new.calderdale.gov.uk/planning-and-building-control/building-control/building-regulations/application)
- Does not do: Gateway tools only serve HRBs, which small firms rarely build.

**6. Contracts and claims**
- Document Crunch: now Trimble, enterprise (see above).
- Kontrak (UK, JCT 2024, plain-English report, for small subcontractors; described as launching 2026) — [Kontrak](https://kontrak.co.uk/)
- LazyQS (JCT and NEC3/NEC4 subcontracts, letters of intent; first review free) — [LazyQS](https://www.lazyqs.co.uk/contract-review); [LazyQS NEC](https://www.lazyqs.co.uk/nec-contract-review)
- Groundwork AI (JCT, NEC, FIDIC, bespoke; from £29; free first review) — [Groundwork](https://groundworkapp.co.uk/)
- Lexilio (FIDIC, NEC, JCT, AIA; aimed at larger commercial teams) — [Lexilio](https://lexilio.co/platform)
- Does not do: review a contract once, before signing. None found that follows the job afterwards (payment notice dates, variations approved by email, delay notices). Most small domestic jobs run on a quote and emails, not JCT (guess).

**7. Document control**
- Trunk Tools, Procore agents, Document Crunch: enterprise, quote only (above and background).
- Does not do: no small-firm tool found that files a builder's Gmail, WhatsApp and PDFs by job and answers questions over them. (Search did not target this directly; marked as a gap, not proven absence.)

**8. Site diaries and photos**
- Sitemate (Storm agent): drafts diaries from photos, voice notes; supervisor signs off; price not found — [Sitemate](https://sitemate.com/uk/commercial/site-diary-app-software/)
- BuildPass: voice-to-text diary, AI summaries; quote per admin user; Australian, available in UK — [Gather comparison](https://www.gatherinsights.com/en/comparisons/best-site-diary-software)
- Site Diary (Script & Go) £15 per user/month; SiteSurvey from £13 to £25 per user/month; ConstruLog free tier (3 AI reports a month) — [Gather](https://www.gatherinsights.com/en/comparisons/best-site-diary-software); [SiteSurvey](https://sitesurvey.app/site-diary-app/); [ConstruLog](https://construlog.com/construction-daily-report-app)
- Gather says its AI diary flags NEC compensation events — [Gather](https://www.gatherinsights.com/en/comparisons/best-site-diary-software)
- Does not do: this step is well served and cheap. Diaries are a record; few tools turn diary entries into delay or variation notices for small firms (Gather does for NEC teams).

**9. Handover, O&M and golden thread**
- The golden thread is a statutory duty for HRBs only; lower-rise buildings have no statutory golden thread, but clients increasingly ask for the same discipline — [BuildCopilot guide](https://buildcopilot.ai/guides/golden-thread-construction-explained); [CLC guidance](https://www.constructionleadershipcouncil.co.uk/wp-content/uploads/2024/08/CLC-Golden-Thread-Guidance.pdf)
- No specific software is mandated — [Liaison Systems](https://www.liaisonsystems.com/blog/your-o-and-m-manual-isnt-the-golden-thread-understanding-the-difference); [Access Group](https://www.theaccessgroup.com/en-gb/construction/resources/what-is-golden-thread-construction/)
- Vendor tools found are aimed at HRB duty holders (Threadsovereign, Coldai) — [Threadsovereign](https://threadsovereign.co.uk/formal-handover); [Coldai](https://coldai.org/industries/engineering-construction/building-safety-act-golden-thread/)
- Does not do: no affordable AI tool found that builds a handover pack for a small domestic job (certificates, warranties, building control completion, guarantees) and checks what is missing.

**10. Procurement of materials**
- Parspec: US, MEP-focused, funded (above).
- Trade Price, Sleepless Tradesman: price lookups for quotes (above).
- Does not do: no tool found that tracks orders, deliveries and price rises across a job for a small UK builder. Search was light here.

**11. Subcontractor vetting**
- CHAS: about £429 to £909 or £949 a year by tier (sources disagree on top tier) — [TradeComply](https://www.tradecomply.co.uk/guides/chas-cost)
- Constructionline: from about £219, £399 or £489 a year plus joining fee, by turnover (sources disagree) — [TradeComply](https://www.tradecomply.co.uk/guides/constructionline-explained-bronze-silver-gold-and-what-subco); [Bizmentor](https://bizmentor.uk/blog/chas-vs-constructionline-vs-safecontractor/)
- These are accreditations bought by the subcontractor, not AI checking tools; no AI document checking was found in either — [TenderReady](https://tenderready.co.uk/blog/construction-accreditation-costs)
- Trueleveler markets AI subcontractor vetting by document analysis in the UK — [Trueleveler](https://trueleveler.com/blog/uk-ai-subcontractor-vetting-document-analysis)
- Expiry tracking for insurance and tickets exists (ExpiryEdge lists options) — [ExpiryEdge](https://expiryedge.com/blogs/best-subcontractor-compliance-software-uk/)

### Inferences
- Where small UK firms are served, it is by cheap single-step apps (quotes, diaries, RAMS, one-off contract review). Nobody joins the steps: the same job's emails, contract, payment dates, diary, variations and handover sit in different apps or none.
- The rules and building-control tools serve designers and HRBs. For a small builder doing extensions and refurbs, the regulation questions arise on site, not at design stage (guess).

### Gaps
- Prices not found: Sitemate Storm, BuildPass, Planda, Truelens, AEC Foundry, Kontrak, LazyQS, Trueleveler, NBS Chorus.
- RIBA-specific tools and Bild, Part3, Kojo, Inkpen were not researched in depth.
- Procore for small firms: no UK small-firm price found beyond background (quote only).

## Trades apps: AI features and complaints

### Takeaway
Trades apps have added light AI (writing help, bill reading, photo summaries), often only on top plans. Complaints are about support, sync, offline use, price and learning curve, not about missing AI. Some Buildertrend users say it is slow to add AI.

### Cited Findings
- Buildertrend: about 4.4/5 from 2,650 reviews on G2 and Capterra (aggregator, March 2026); reviewers say it has been slower to add AI than startups; one praises an AI feature that turns photos into a client summary; common complaints are learning curve and price — [G2](https://www.g2.com/products/buildertrend/reviews); [Capterra](https://www.capterra.com/p/70092/Buildertrend/reviews/); [ToolRadar](https://toolradar.com/tools/buildertrend)
- Tradify: SmartTools only on the Plus plan (May 2026); 4.7/5 from 152 Capterra reviews; complaints about offline use, a crowded scheduler with more staff, and support — [Top Rated AI Software](https://topratedaisoftware.com/article/tradify-review); [Capterra Tradify](https://www.capterra.com/p/152413/Tradify/reviews/?page=2); [Fervor Studio](https://fervorstudio.ca/news/tradify-review-pricing-alternatives/)
- Fergus: no useful G2 or Capterra review evidence found.

### Inferences
- AI is a feature checkbox in trades apps, not the reason people buy. They buy for quotes, invoices and scheduling (guess from complaint themes).

### Gaps
- Trustpilot complaints about AI features specifically were not found.

## What customers pay for, why they churn, and UK small-firm AI adoption

### Takeaway
Small contractors drop software because of time, staff resistance and learning curve more than price, though cost is top for those not using estimating software. In the UK, 57% of construction businesses report more AI use than a year ago, mostly for admin. No reliable data splits AI adoption by small firm size.

### Cited Findings
- AGC and Sage 2025 survey (1,100+ contractors, US): 36% cite staff resistance, 39% lack of time to set up and train — [Bluebeam](https://www.bluebeam.com/resources/estimating-software-user-adoption/); [TrueLook](https://www.truelook.com/blog/construction-technology-slow-in-adoption-how-do-we-bridge-the-gap)
- Vendor survey of small contractors without estimating software: 34% say too expensive for their job volume, 28% learning curve (worse over 50); they stay with Excel because it is free and known — [EstimatorSuite](https://estimatorsuite.com/research/2026-contractor-software-adoption-survey/)
- Field adoption is said to average 30 to 50% versus 70 to 90% in the office; churn risk sits at renewal (vendor analysis) — [SaasDash](https://saasdash.ai/blog/constructiontech-saas-field-adoption-challenge)
- Subcontractor survey: "almost never a software problem; it is a workflow problem" — [Visibuild](https://visibuild.com/news/construction-subcontractor-software-adoption-survey/)
- NBS Digital Construction Report 2025: 43% of construction respondents and 49% of architects use AI; sample 550+, over 200 architects, no firm-size split — [RIBAJ](https://www.ribaj.com/intelligence/artificial-intelligence-ai-technology-uptake-digital-construction-report-2025/); [NBS press](https://www.thenbs.com/about-nbs/press-releases/ai-adoption-surges-as-digital-anxiety-grips-the-construction-sector)
- FMB and CIOB State of Trade (Nov 2026): 57% use AI more than a year ago; 80% of users for admin, 42% for quotes and tenders (already cited in background) — [Specification Online](https://specificationonline.co.uk/sections/sustainability/articles/2026-11-11/ciob/builders-embrace-ai-as-pressures-mount-across-construction)

### Inferences
- A tool that needs setup or data entry will lose. One that works inside tools the builder already uses (email, WhatsApp, Claude) avoids the training and field-adoption barrier (guess, consistent with the findings above).

### Gaps
- No neutral UK data on churn or spend for small builders. The "77% of software goes unused" figure seen in one blog has no traceable source and should not be used.

## How compliance tools frame what they do

### Takeaway
Successful tools sell an outcome in a few words: "know before you sign", "cut checking time 73%", "reduce errors and waste", "risk management". They do not sell "AI search over documents". Compliance tools also face a trust problem: they promise compliance on the homepage and disclaim it in the terms (background report).

### Cited Findings
- Kontrak: "Know Before You Sign", plain-English report — [Kontrak](https://kontrak.co.uk/)
- Truelens: "73% less time checking" Gateway 2 packs, but experts still review flags — [Construction Management](https://constructionmanagement.co.uk/ai-tool-cuts-time-spent-checking-gateway-2-submissions/)
- Trunk Tools: framed as reducing construction errors and waste — [CNBC](https://www.cnbc.com/2025/08/01/trunk-tools-ai-reduce-construction-error-waste.html)
- Document Crunch: framed by Trimble as "risk management and document compliance" — [Trimble](https://investor.trimble.com/news/news-details/2026/Trimble-to-Acquire-Document-Crunch-to-Add-AI-Powered-Risk-Management-and-Document-Compliance-to-Trimble-Construction-One-Project-Delivery-Ecosystem/default.aspx)
- AEC Foundry states plainly that its review does not make an application compliant or predict the decision — [AEC Foundry](https://www.aecfoundry.com/workflows/gateway-2-readiness-review)
- Commentary says AI earns its place in checking, not deciding; duty holders still decide and sign — [Coldai](https://coldai.org/industries/engineering-construction/building-safety-act-golden-thread/)

### Inferences
- For small builders the likely winning frames are money and time: "don't miss a pay less notice", "get paid for every change the client approved", "pass building control first time". "Semantic search" means nothing to them (guess).
- Honest framing ("checks, you decide") matches both the law and the trust gap found in background.

### Gaps
- No evidence found on which frame converts better for small firms (no A/B or survey data).

## Workflow steps where small UK firms have no affordable AI tool

### Takeaway
Our inference from the map above: the open steps are the ones in the middle and end of a job, where facts are scattered across emails and papers. Each "no tool found" means our searches found nothing, not proof that nothing exists.

### Cited Findings
- Building control for small domestic work (Full Plans or Building Notice pack check): no tool found; AI tools exist only for HRB Gateway 2 — [Construction Management](https://constructionmanagement.co.uk/ai-tool-cuts-time-spent-checking-gateway-2-submissions/); [Applywell](https://applywell.co.uk/)
- Handover packs for non-HRB jobs: golden thread tools target HRBs; no small-job tool found — [BuildCopilot](https://buildcopilot.ai/guides/golden-thread-construction-explained)
- Contract follow-through after signing (payment notices, variations, delay notices): UK contract tools review once, before signing — [Kontrak](https://kontrak.co.uk/); [LazyQS](https://www.lazyqs.co.uk/contract-review); [Groundwork](https://groundworkapp.co.uk/)
- Document control and Q&A over one job's emails and files: only enterprise tools found (Trunk Tools, Procore, Trimble) — [Construction Industry AI](https://www.constructionindustry.ai/funding/trunk-tools-40m-series-b-insight-partners/); [Procore](https://www.procore.com/press/procore-advances-the-future-of-construction-with-new-ai-innovations)
- Leads from planning data for small private work: Barbour ABI and Glenigan cost £4K+ a year — [SiteLens](https://sitelens.co.uk/insights/glenigan-vs-barbour-abi/)
- Subcontractor paperwork checks by the main builder: accreditations exist, AI document checking not found in CHAS or Constructionline — [TenderReady](https://tenderready.co.uk/blog/construction-accreditation-costs)
- Spec and product checks for builders (not architects): NBS tools serve specifiers — [NBS Source](https://manufacturers.thenbs.com/products/nbs-source)

### Inferences
- Ranked by fit for builders_lab (guess): (1) contract and payment follow-through from job emails, (2) handover and missing-items check for ordinary jobs, (3) building control readiness for domestic work, (4) subcontractor paperwork checks, (5) cheap planning leads. All already sit in the builders_lab demo or plan, which supports the direction.
- Well-served or crowded steps to avoid: site diaries (£0 to £25 a user), quotes, RAMS, one-off contract review, bid writing.

### Gaps
- No direct search was made for "AI that reads a builder's Gmail by job"; a targeted check is needed before claiming no one does it.
- No accuracy or customer evidence for any small UK tool found here.
