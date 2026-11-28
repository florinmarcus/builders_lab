# UK public datasets a builders' product could harvest and search

Research date: 28 Nov 2026. England first. Each finding has a source. Guesses are marked "Guess".
Several findings come from search-engine summaries of the page, not a full page read; these are marked "(search summary)" and should be checked before they are quoted in a deck.

## Public procurement: Find a Tender, Contracts Finder, the Central Digital Platform

### Takeaway
All public tender notices in England now flow into one free, open feed: the enhanced Find a Tender service (the Central Digital Platform), live since 24 Feb 2025, with an OCDS JSON API and Open Government Licence data. Contracts Finder runs in parallel for below-threshold notices until about May 2027. The data is easy to get. The value for a small builder is in reading the long free-text descriptions and lot details, which plain CPV-code filters handle badly.

### Cited Findings
- Find a Tender offers notices as OCDS JSON through two API endpoints (release packages and record packages), mapped to OCDS v1.1.5. — [Find a Tender developer docs](https://www.find-tender.service.gov.uk/Developer/Documentation)
- The same notices are also published as daily ZIP files of XML (one file per notice) on data.gov.uk ("UK Public Procurement Notices", Crown Commercial Service). — [Find a Tender developer docs](https://www.find-tender.service.gov.uk/Developer/Documentation)
- Notice data is under the Open Government Licence v3.0. — [Find a Tender developer docs](https://www.find-tender.service.gov.uk/Developer/Documentation)
- The developer page gives no rate limits. — [Find a Tender developer docs](https://www.find-tender.service.gov.uk/Developer/Documentation)
- A third-party listing says the API needs no authentication and is free (secondary source, not confirmed on the official page). — [Apify listing](https://apify.com/civicrows/uk-find-a-tender-notices)
- The enhanced Find a Tender service is the Central Digital Platform under the Procurement Act 2023. It went live on 24 Feb 2025 and joins notice publishing, supplier registration and supplier information in one system; it publishes to OCDS across the procurement lifecycle. (search summary) — [CDP factsheet, gov.uk](https://www.gov.uk/government/publications/procurement-act-2023-short-guides/central-digital-platform-factsheet-html); [CDP and publication guidance](https://assets.publishing.service.gov.uk/media/671901cf574806fd4207bed3/Guidance_-_Central_Digital_Platform_and_Publication_of_Information_FINAL.pdf)
- New below-threshold opportunities must be advertised on Find a Tender under the Act. (search summary) — [Below-threshold guidance, Mar 2026](https://assets.publishing.service.gov.uk/media/69aeb1946827004e30b8a52a/2026-03-04_-_Guidance_-_Below_Threshold_FINAL_pdf_links_.docx.pdf)
- The Procurement (Amendment) (No. 2) Regulations 2026, in force 1 July 2026, deferred by seven months the date when authorities must stop publishing below-threshold notices on Contracts Finder. That puts the stop date around May 2027. (search summary) — [Osborne Clarke, July 2026](https://www.osborneclarke.com/insights/regulatory-outlook-july-2026-regulated-procurement); [PPN 019 update, gov.uk](https://gov.uk/government/publications/ppn-019-requirements-to-publish-on-contracts-finder/update-to-legal-requirements-to-publish-procurement-information-on-contracts-finder)
- Thresholds for almost all contract types were lowered slightly from 1 Jan 2026, so more contracts fall under the regime. (search summary) — [Osborne Clarke, Feb 2026](https://www.osborneclarke.com/insights/regulatory-outlook-february-2026-regulated-procurement)
- From 1 Apr 2026, suppliers awarded notifiable below-threshold contracts must register on the Central Digital Platform and get a unique identifier, which goes into the contract details notice. (search summary) — [New legislative requirements under the Procurement Act 2023](https://www.gov.uk/government/publications/procurement-act-2023-short-guides/new-legislative-requirements-under-the-procurement-act-2023-html)
- Find a Tender publication is tracked by the Open Contracting Partnership's data registry. — [OCP data registry](https://data.open-contracting.org/en/publication/41)

### Inferences
- Guess: the new supplier identifier in contract details notices means award data can be joined to supplier records. That would show which local firms win small council and housing association works. Worth testing on real notices.
- Guess: council small works under the below-threshold limit and quotes under a council's own floor are not advertised at all, or only on council e-tendering portals (In-Tend, ProContract, Delta and so on). Those portals usually need a login and their terms limit scraping. So the open feed misses the smallest jobs a micro builder wants.
- Semantic search adds value here. Notice descriptions, lot text and "suitable for SMEs" wording are free text; CPV codes for construction (45xxxxxx) are broad and often wrong.

### Gaps
- No figure found for the number or value of small construction contracts (for example under £100k) published per year. It could be counted from the OCDS feed with CPV 45 and a value filter; not done.
- No source checked for housing association tendering volumes or for small works frameworks (e.g. regional frameworks for repairs and voids).
- Rate limits and paging rules for the OCDS API were not documented on the page read.

## EPC register and retrofit funding schemes as lead sources

### Takeaway
EPC data (domestic, non-domestic, display) is available in bulk and by API from a new MHCLG service launched in 2026, with heavy use (34.7 million API calls in one month). Each certificate carries recommendation text, so it suits semantic search ("homes in my area with solid walls and recommended internal insulation"). The licence is OGL with address-field limits under the older terms; check the current copyright page. Retrofit scheme statistics are published, but only as aggregates by local authority, not as lists of homes or installers.

### Cited Findings
- EPC open data moved to a new service, "Get energy performance of buildings data" (get-energy-performance-data.communities.gov.uk), which replaces the Energy Performance of Buildings Data platform; individual certificate lookups stay on the EPC Register. — [MHCLG Digital blog, 9 Jul 2026](https://mhclgdigital.blog.gov.uk/2026/07/09/shaping-the-future-of-open-data-the-new-open-data-communities-service/)
- The new service has an endpoint that logs when certificates change or are dropped. In May (2026) it had 6,100 users, 2,219 download requests and 34.7 million API requests. — [MHCLG Digital blog, 9 Jul 2026](https://mhclgdigital.blog.gov.uk/2026/07/09/shaping-the-future-of-open-data-the-new-open-data-communities-service/)
- The older API docs cover domestic, non-domestic and display certificates; the licence is set out on a copyright page. — [EPC API docs](https://epc.opendatacommunities.org/docs/api); [EPC copyright page](https://epc.opendatacommunities.org/docs/copyright)
- An older commentary says domestic EPC data is reusable under OGL except the address and postcode fields, which fall under more restrictive Royal Mail terms. Predates the 2026 service. — [Owen Boswarva blog](https://owenboswarva.com/blog/post-hou2.htm)
- Searchland sells a cleaned EPC API built from this open data, priced separately. — [Searchland EPC API](https://searchland.co.uk/our-apis/epc-api-new)
- The Great British Insulation Scheme ended on 31 Mar 2026. Its statistics come from the Ofgem register and include local authority breakdowns (households upgraded per 100,000). (search summary) — [GBIS release, April 2026](https://www.gov.uk/government/statistics/great-british-insulation-scheme-release-april-2026/summary-of-the-great-british-insulation-scheme-april-2026)
- The Household Energy Efficiency statistics cover ECO, GBIS and the Warm Homes schemes. ECO was the largest scheme in 2025 at 60,500 households upgraded; GBIS upgraded 92,700 households since 2023; the two Warm Homes schemes were a small share in 2025. (search summary) — [HEE detailed release, March 2026](https://assets.publishing.service.gov.uk/media/69ba6cf126909a14239612ed/HEE_Stats_Detailed_Release_March_2026.pdf)

### Inferences
- EPC recommendations ("internal or external wall insulation", "replace boiler", "floor insulation") plus property age and wall type give a lead list for retrofit work at street level. This is a real semantic-search use, though the text is semi-structured (a fixed list of recommendation phrases), so filters may do most of the work. Guess.
- Retrofit scheme data is aggregate only. It shows where money is flowing, not which homes. Leads would come from becoming a scheme installer (TrustMark, PAS 2035), not from the data. Guess.
- Data protection matters: EPC data is about homes, and linked to an address it can be personal data. Marketing to homeowners from it needs a GDPR check. Guess, not verified.

### Gaps
- The current licence text on the new 2026 service was not read. The address restriction may have changed.
- No source checked for Warm Homes: Local Grant or Warm Homes: Social Housing Fund lists of participating councils or housing providers, which would be the real lead source for small firms.
- Total EPC volume (number of certificates) not confirmed in this session.

## Land Registry, Companies House and The Gazette: checking clients, firms and subcontractors

### Takeaway
All three are free and mostly OGL. Price paid is structured (filters, not semantic search). Companies House gives company profiles, officers, filing history and some accounts as data, free. The Gazette carries insolvency notices under OGL, but personal data is excluded from reuse. The use case is risk: "is this client or subcontractor about to go bust?". This is mostly lookups and alerts, not semantic search.

### Cited Findings
- Price Paid Data covers sales in England and Wales, excludes sales not lodged or not for value, is free, and is under OGL v3.0 with a Crown copyright attribution line. — [Price Paid Data downloads, gov.uk](https://www.gov.uk/government/statistical-data-sets/price-paid-data-downloads); [Use land and property data](https://use-land-property-data.service.gov.uk/)
- Price paid files are refreshed on the 20th working day of each month, with records flagged as added, changed or deleted. — [About the price paid data](https://www.gov.uk/about-the-price-paid-data)
- Companies House publishes a free accounts data product: ZIP files of electronically filed accounts. These are about 60% of the 2.2 million accounts filed each year. — [Companies House data products](https://www.gov.uk/guidance/companies-house-data-products); [Accounts data product FAQ](https://resources.companieshouse.gov.uk/infoAndGuide/faq/accountsDataProduct.shtml)
- Companies House runs a streaming API for live changes to company data. — [Companies House blog, 2019](https://companieshouse.blog.gov.uk/2019/10/24/launching-our-streaming-api-service-for-company-data/)
- Companies House made its records free to access in 2015. — [Companies House blog, 2015](https://companieshouse.blog.gov.uk/2015/06/22/free-access-to-over-170-million-company-records/)
- The Gazette says its content is Crown copyright, free to reuse under OGL, but the licence does not cover reuse of personal data. — [The Gazette: re-using our data](https://www.thegazette.co.uk/data)
- The Gazette also runs a paid, subscription data service for structured commercial use. — [Gazette data service](https://thegazette.co.uk/dataservice); [Gazette data service pricing](https://www.thegazette.co.uk/all-notices/content/103871)

### Inferences
- A builder's checks ("is my client's company still active? any winding-up petition? accounts overdue?") map to Companies House plus Gazette corporate insolvency notices. Corporate notices are about companies, so the personal-data limit is less of a problem than for personal bankruptcy notices. Guess.
- Semantic search adds little here. These are structured records best handled by lookup tools and alerts. Accounts notes and Gazette notice text are free text but short.
- Price paid helps an architect or builder judge a client's budget or a street's value. Low priority for a small builder. Guess.

### Gaps
- Exact Companies House API rate limits and current terms were not read.
- Gazette data service prices were found but not opened.
- Land Registry title registers and ownership data (paid, per title) were not covered.

## HSE enforcement, Building Safety Regulator registers, building control data

### Takeaway
HSE publishes registers of enforcement notices (last five years) and convictions (organisations up to ten years), with a dedicated construction view since April 1999. The Building Safety Regulator publishes searchable registers of building control approvers and building inspectors. Both are web search pages; I found no bulk download or API, and no stated reuse licence. Notice text describes the breach in free text, so semantic search could add value ("prosecutions for unprotected roof edges on house extensions").

### Cited Findings
- HSE keeps a public register of convictions from its prosecutions; organisation cases stay for up to ten years. — [HSE register of convictions and notices](https://www.hse.gov.uk/enforce/convictions.htm)
- Enforcement notices are published five weeks after service and stay on the register for five years. HSE says some notices are on a temporary register while it makes technical updates, so users may need to check both. (search summary) — [HSE: find an improvement or prohibition notice](https://www.hse.gov.uk/enforce/find-an-improvement-or-prohibition-notice.htm)
- HSE has a construction page covering notices and prosecutions against the construction industry since April 1999. — [HSE construction enforcement register](https://hse.gov.uk/Construction/resources/enforcementregister.htm)
- HSE publishes local authority prosecutions from the last five years. — [HSE local authority prosecutions](https://www.hse.gov.uk/laU/prosecutions.htm)
- No licence or reuse terms for the HSE registers were found in this session.
- The BSR has searchable registers of building control approvers (private firms) and building inspectors, for England and Wales. Approver entries show name, address, type of work, registration dates and conditions; registration lasts five years. — [HSE building control registers](https://www.hse.gov.uk/building-safety/building-control/building-control-registers.htm); [Find a registered building control approver in England](https://www.gov.uk/guidance/find-a-registered-building-control-approver-in-england)
- The Planning Portal lists only approvers who accept applications through its own service. — [Planning Portal approvers directory](https://www.planningportal.co.uk/approved_inspectors_directory)

### Inferences
- The HSE register is the "avoid risk" and "check firms" source: before hiring a subcontractor, see if they have notices. It is also teaching material: real breach text for toolbox talks. Guess.
- Scraping the HSE register: the site is gov.uk-style and HSE content is often under OGL, but I did not confirm this for the register. Treat as unconfirmed.
- The BSR registers are small and structured. Useful for a "is this inspector real?" lookup, not for semantic search.

### Gaps
- Building control approvals and completion certificates from councils: not researched. Councils keep a building control register, but I found no national open dataset. Guess: it would need council-by-council scraping, as with planning.
- HSE register licence and any bulk export: unknown.

## Construction product information

### Takeaway
Product data is the weakest open area. BBA certificates are free PDFs per product, but there is no bulk feed and the search tool was being rebuilt. OPSS is the national construction products regulator; its Product Safety Database is closed to the public, though gov.uk lists product alerts and recalls. LABC Registered Construction Details, declarations of performance and NBS were not confirmed in this session. Certificates and datasheets are long unstructured PDFs, so semantic search fits well, but reuse rights belong to the certificate body or manufacturer.

### Cited Findings
- The BBA Agrément scheme gives fitness-for-purpose assessments for construction products. — [BBA Agrément Certificate scheme, Dec 2022](https://www.bbacerts.co.uk/wp-content/uploads/2022/12/Agrement-Certificate-Scheme-1-December-2022-1.pdf)
- BBA said it was re-developing its certificate search. (search summary) — [BBA news](https://www.bbacerts.co.uk/news-and-media/news/bba-continues-implementation-of-efficiencies-for-a-better-client-experience/)
- BBA certificates are published as PDFs, often hosted by manufacturers, and tell readers to check validity and latest issue with the BBA. — [Example: Sika BBA 16/5291](https://gbr.sika.com/dam/dms/gb01/j/BBA-16_5291-Sika-Bituseal-S-115-Issue-2.pdf)
- NBS indexes BBA documents in its publication index. — [NBS publication index, BBA](https://www.thenbs.com/PublicationIndex/documents?Pub=BBA&page=283)
- OPSS is the UK regulator for construction products and most consumer goods; gov.uk lists construction product alerts, reports and recalls. — [National regulation: construction products, gov.uk](https://www.gov.uk/guidance/national-regulation-construction-products)
- The Product Safety Database is for the product safety community; access needs a sign-in. — [Product Safety Database](https://www.product-safety-database.service.gov.uk/); [How to use the PSD](https://www.product-safety-database.service.gov.uk/help/about)
- An OPSS-commissioned report reviews construction product incident datasets. — [Construction product incident data, gov.uk](https://www.gov.uk/government/publications/construction-product-incident-data-identification-and-evaluation)

### Inferences
- A product-check feature would have to work from manufacturer-published PDFs (datasheets, DoPs, BBA certificates) fetched one by one. Copyright stays with the publisher. Indexing them for search is likely tolerated, but republishing full text is not. Guess; needs a legal view.
- The best builder use is narrow: "is this certificate still valid, and does it cover my use?". A semantic search over certificate text answers the second part. Guess.

### Gaps
- LABC Registered Construction Details: searches returned nothing. Status, access and terms unknown.
- CE/UKCA declarations of performance: no central UK register found or checked. Guess: none exists; DoPs sit with each manufacturer.
- NBS (paid specification and product data) pricing and licence not checked.
- Other Agrément bodies (e.g. KIWA, LABC Assured) not checked.

## Heritage and planning constraints: listed buildings, conservation areas, Article 4, TPOs, flood risk

### Takeaway
The MHCLG Planning Data platform (planning.data.gov.uk) holds conservation areas, Article 4 directions, tree preservation orders, listed buildings, flood risk zones and brownfield land under OGL, with an API, but warns coverage is incomplete. Historic England's National Heritage List is OGL for commercial use, downloadable with APIs. Listing descriptions are long free text, a good fit for semantic search ("Grade II houses with original sash windows near me"). Most other constraints are map layers: spatial lookups, not text search.

### Cited Findings
- planning.data.gov.uk lists datasets including conservation area, Article 4 direction area, brownfield land, flood risk zone, listed building, locally listed building, tree preservation zone and order, local plan and conservation area documents, and a permitted development right category. Content is OGL v3.0. The service is in beta and says data "may be incomplete and not yet cover all of England". It has an API (/docs). — [Planning Data datasets](https://planning.data.gov.uk/dataset/)
- Historic England licenses its datasets for commercial and non-commercial use under OGL v3; NHLE data is available in a range of formats and APIs through its Open Data Hub. Users must not imply endorsement, and must not scrape the website for Heritage at Risk data. (search summary) — [Historic England Open Data Hub terms](https://historicengland.org.uk/terms/website-terms-conditions/open-data-hub/); [Open Data Hub](https://historicengland.org.uk/listing/the-list/open-data-hub/)
- NHLE is listed on the government API catalogue. — [api.gov.uk: NHLE](https://www.api.gov.uk/he/national-heritage-list-for-england-nhle)

### Inferences
- A builder use: before quoting, check if the house is listed, in a conservation area or under an Article 4 direction, so they know consent is needed. That is a spatial lookup by address, not semantic search.
- An architect use: search listing descriptions by feature. This is real semantic-search value.
- Gaps in council coverage on planning.data.gov.uk mean the product must say "no record" is not "no constraint". Guess, but follows from the beta warning.

### Gaps
- Party wall: no public register exists as far as I know (Guess). Party wall awards are private documents.
- Permitted development rules are law text (legislation.gov.uk, already covered in the background report), not a dataset.
- Environment Agency flood map licence and API not checked directly in this session.

## Site data: coal mining, radon, contaminated land

### Takeaway
Some Coal Authority (now the Mining Remediation Authority) layers, such as surface hazards, are free under OGL; most mining data needs a licence tied to the end use. Radon potential data is delivered by BGS under OGL with a UKHSA credit line (search summary, confirm). Contaminated land registers are held by each council; not researched. These are spatial layers for "avoid risk" checks, not text for semantic search.

### Cited Findings
- The surface hazards dataset is free under OGL. — [Surface hazards metadata](https://assets.publishing.service.gov.uk/media/5d2878fded915d69013fbc2b/Surface_Hazards_Metadata_V4.pdf); [Free of charge coal mining information](https://www.gov.uk/guidance/using-coal-mining-information)
- Other coal mining data is not sold; it is licensed with terms that depend on end use. A free Data Exploration Licence covers research and development. — [Licensable coal mining data](https://www.gov.uk/guidance/licensable-coal-mining-data); [Data exploration licence guidance](https://www.gov.uk/government/publications/coal-authority-data-exploration-licence/guidance-notes-for-applicants-for-data-exploration-licences)
- BGS says radon data it delivers is under OGL with an acknowledgement naming BGS and UKHSA. (search summary; page not opened) — [BGS OGL page](https://www.bgs.ac.uk/?p=90990)

### Inferences
- A commercial product would likely need a Coal Authority commercial licence for anything beyond the OGL layers. Guess.
- Builders already get these through conveyancing search reports; a builder product gains little by holding them. Guess.

### Gaps
- Contaminated land registers (Part 2A, one per council) not researched.
- Utilities (buried services, e.g. LinesearchbeforeUdig, National Underground Asset Register) not researched.
- UKHSA's own radon licence page not found.

## Commercial products already selling this data

### Takeaway
Construction leads (Barbour ABI, Glenigan) are sold on annual, sales-led contracts; one vendor figure puts the average Barbour ABI subscription at about £7,500 a year. Tender alerts are cheaper: BidStats lists £350 to £800 a year. Land tools (Searchland, LandInsight) cost about £195 per user per month and up. All sell mostly structured data and alerts; I found no evidence any of them is built for a micro builder who speaks Romanian or works by voice.

### Cited Findings
- Glenigan uses a tiered pricing model; prices are not published. (search summary) — [Glenigan](https://www.glenigan.com/?p=44)
- Barbour ABI sells yearly licences, priced through sales, with free samples. — [Datarade: Barbour ABI](https://datarade.ai/data-providers/barbour-abi/profile)
- Barbour ABI's own page cites an average annual subscription of about £7,500 (vendor ROI claim). (search summary) — [Barbour ABI ROI page](https://barbour-abi.com/?p=11854)
- BidStats: Standard £350 a year + VAT (one seat, live alerts); Pro £800 a year + VAT (three seats); extra users £150 + VAT. (search summary) — [BidStats pricing](https://alpha-app.bidstats.uk/pricing)
- Tussell does not publish prices; it positions itself as public sector market intelligence. — [Tussell plans](https://www.tussell.com/plans)
- Stotles: third-party site reports tiers from £75 to £475 a month; unverified, product unclear. — [whito.co.uk](https://whito.co.uk/?p=21090)
- Searchland Standard: £195 per user per month for one user, billed annually, ex VAT (G-Cloud 15 pricing document, Jan 2026); Pro on request. — [G-Cloud 15 pricing document](https://assets.applytosupply.digitalmarketplace.service.gov.uk/g-cloud-15/documents/724986/339565102552699-pricing-document-2026-01-27-1302.pdf)
- Searchland claims its top tier is £4,800 ex VAT against £6,000 for LandInsight (vendor claim, period not stated). — [Searchland vs LandTech](https://searchland.co.uk/competitors/searchland-vs-landtech)
- LandInsight has Starter, Pro and Unlimited tiers (Starter: 100 ownership and 25 planning views a month). Prices not captured. — [LandInsight pricing](https://land.tech/landinsight-pricing-plans)
- Searchland says it refreshes planning data every 24 hours and resells EPC data via API. — [Searchland EPC API](https://searchland.co.uk/our-apis/epc)

### Inferences
- The price gap is large: a micro builder will not pay £7,500 a year for leads. An assistant that reads free OGL sources (Find a Tender, planning, EPC) and answers in the builder's language could sit well below these prices. Guess.
- None of these vendors appear to offer semantic search over notice text as the core feature; they sell filters and alerts. Not verified feature by feature.

### Gaps
- Builder's Profile (supplier prequalification) not checked.
- Glenigan and LandInsight actual prices not found.

## Catalogue summary: which sources suit semantic search

### Takeaway
Best fits for semantic search (long free text, open licence, bulk access): Find a Tender notices, council planning documents (already harvested), Historic England listing descriptions, EPC recommendations, and HSE notice text (licence unconfirmed). Structured lookups, not semantic search: Companies House, price paid, BSR registers, coal and radon layers. Weakest open area: product certificates and datasheets.

### Cited Findings
| Source | Holds | Access | Licence | Updates | Free text? | Use case |
|---|---|---|---|---|---|---|
| Find a Tender (CDP) | All public tender and award notices | OCDS API, daily XML on data.gov.uk | OGL v3 | Continuous | Yes | Finding work |
| Contracts Finder | Below-threshold notices, until ~May 2027 | Web, API | OGL (Guess) | Continuous | Yes | Finding work |
| Planning Data platform | Conservation areas, Article 4, TPOs, listed, flood zones | API, downloads | OGL v3 | Varies; incomplete | Some (documents) | Avoiding risk |
| Historic England NHLE | Listed building entries | Download, API | OGL v3 | Not checked | Yes | Architects, avoiding risk |
| EPC data service | Certificates and recommendations | API, bulk | OGL, address limits (older terms) | Not stated; change-log endpoint | Partly | Finding retrofit work |
| Retrofit scheme stats | Aggregates by council | Gov.uk tables | OGL (Guess) | Monthly then ended (GBIS) | No | Market sizing |
| Price paid | Sales prices | Bulk CSV, linked data | OGL v3 | Monthly | No | Client budget |
| Companies House | Companies, officers, accounts | API, bulk, stream | Free | Live | Little | Checking firms |
| The Gazette | Insolvency notices | Web, data service | OGL, no personal data | Daily | Short | Checking firms |
| HSE registers | Notices, convictions | Web search only | Not found | Weekly-ish (Guess) | Yes | Checking firms, safety |
| BSR registers | Approvers, inspectors | Web search | Not found | Not checked | No | Checking inspectors |
| BBA certificates | Product certificates | Per-product PDF | Publisher copyright | Per certificate | Yes | Checking products |
| Coal Authority | Mining hazards | Download, licence | OGL for some layers | Not checked | No | Avoiding risk |

Sources for each row are in the sections above.

### Inferences
- The next harvest after planning should probably be Find a Tender, because it is open, national, free text and directly about finding work. Guess, to be weighed by the report writer.

### Gaps
- Volumes (row counts, document counts) were not gathered for most sources.
