# Applied AI in Customer Experience

**Independent market research · January 1, 2027**

## Research thesis

Customer experience (CX) software is moving from answering questions to executing workflows such as changing an order, routing a call, or reviewing an interaction for quality. Reliable integrations, clear escalation rules, and repeatable customer outcomes may help explain which products keep customers and grow within accounts. Implementation costs, pricing, and renewal behavior determine how much of that value accrues to the vendor.

The [market map](dashboard.html) covers 22 vendors across four segments. The sample includes 10 companies for deeper research, two watchlist companies, five competitive benchmarks, three historical investment precedents, and two companies tracked for M&A. Customer deployments, financing disclosures, and transaction announcements provide the evidence for each company’s placement.

Several vendors publish customer deployments with reported outcomes, including resolution rates, call volumes, user satisfaction, and time savings. The figures establish where to look for evidence of buyer value. They use different definitions and need case-by-case verification. Across all four segments, a central diligence question is whether standalone products can defend distribution, differentiation, and margins as incumbent helpdesks bundle AI features.

## Segment map

| Segment | Primary buyer | Common workflows | Diligence metrics |
|---|---|---|---|
| Enterprise CX agents | Customer service leadership | Resolve issues, retrieve account context, complete transactions | Net revenue retention, time to deploy, resolution quality |
| Commerce CX | Ecommerce operations or CX leadership | Order status, returns, refunds, shopping assistance | Merchant retention, AI adoption among existing customers, incremental gross profit |
| Voice AI | Contact center operations and engineering | Call routing, reservations, troubleshooting | Cost per successful call, transfer rate, latency, compliance |
| Agent assist and QA | Quality and contact center leadership | Coaching, automated reviews, summaries, CX testing | Quality coverage, adoption, time saved, expansion |

## Diligence queue

The queue prioritizes public research follow-up. The [source dataset](data/companies.csv) records customer evidence, financing disclosures, and lane rationale for every company.

| Company | Public evidence | First question |
|---|---|---|
| Maven AGI | $50M historical Series B and a reported customer service outcome at Rho. [Financing](https://www.mavenagi.com/resources/series-b) · [Deployment](https://www.mavenagi.com/solutions/customer-service) | How long does deployment take, and what share of revenue comes from recurring software versus services? |
| Level AI | $39.4M historical Series C and an automated QA deployment at Empyrean. [Financing](https://thelevel.ai/blog/levelai-series-c-funding) · [Deployment](https://thelevel.ai/case-studies/empyrean) | Which customer cohorts adopt multiple modules, and where does the product overlap with EvaluAgent? |
| Balto | $37.5M historical Series B in 2021 and a customer case for real-time agent guidance. [Financing](https://www.balto.ai/blog/balto-raises-37-5m-pushes-to-close-execution-gap-for-contact-centers/) | How are adoption and retention for agent guidance changing as autonomous voice products expand? |
| Bland AI | $40M historical Series B, followed by a Series C announcement, and a dealership workflow at Alpha Drive. [Series B](https://www.bland.ai/blog/bland-raises-a-40m-series-b) · [Series C](https://www.bland.ai/blog/series-c) | What is the cost per successful call after telephony and inference costs? |
| PolyAI | $86M historical Series D and a reservation workflow at Golden Nugget. [Financing](https://poly.ai/blog/polyai-raises-86-million-series-d) · [Deployments](https://poly.ai/customers) | Does expansion come from more calls, more locations, or new workflows? |
| Gorgias | $29M historical Series C-2 and AI support and shopping workflows at Caitlyn Minimalist. [Financing](https://www.gorgias.com/blog/series-c2-ai-powered-cx?ref-position=other) · [Deployment](https://www.gorgias.com/customers/caitlyn-minimalist) | What share of helpdesk customers buy AI features, and how does retention vary by merchant size? |
| Observe.AI | $125M historical Series C in 2022 and an automated quality program at DoorDash. [Financing](https://www.observe.ai/press-releases/observe-ai-raises-125m-series-c-to-usher-in-ai-empowered-era-for-contact-centers) | How durable are QA renewals as customers consolidate their contact center software? |
| Voiceflow | Disclosed $15M round and a customer service deployment at Turo. [Financing](https://www.voiceflow.com/stories/voiceflow-raises-15m) | What drives conversion from developer adoption to enterprise contracts? |
| Gladly | A reported AI resolution outcome at Groove Life and more than $200M in cumulative funding reported by the vendor. [Company disclosure](https://www.gladly.ai/innovation-lab/agentic-commerce-launch/) | How do recurring and usage-based revenues contribute to revenue and gross margin? |
| Replicant | $78M historical Series B in 2022 and a customer case covering seasonal demand at Bulwark. [Financing](https://www.replicant.com/blog/replicant-series-b-announcement) | How do retention and automation ROI vary across home services, insurance, and transport? |

## Watchlist and transaction monitoring

- **Yuma AI.** Validate the automation rate reported for EvryJewels and check customer concentration. [Financing disclosure](https://yuma.ai/blogs/yuma-ai-raises-5-million-to-transform-e-commerce-customer-support-with-advanced-ai-agents)
- **Retell AI.** The company disclosed a $4.6M seed round and later reported a $100M annualized revenue run rate. Verify the revenue mix across direct enterprise customers, resellers, and developer usage. [Company update](https://www.retellai.com/blog/seed-announcement)
- **Ada and Forethought.** Track the status and commercial implications of Ada's announced combination with Dialpad and Forethought's inclusion in Zendesk. [Ada announcement](https://www.ada.cx/full-stack-with-dialpad/) · [Forethought company profile](https://forethought.ai/about)

## Research workflow

1. Record the buyer, named customer, deployed workflow, reported outcome, and source for each candidate.
2. Apply the [scoring rubric](README.md#screening-methodology) and document why each company belongs in its research lane. Check ownership and transaction status, and identify the closest product alternatives.
3. Validate pricing and unit economics through public pricing, customer references, and management conversations as available. Record the denominator, period, and quality threshold for each outcome.
4. Use the largest open question to guide the next diligence step.

## Investment precedents

Three companies with public investment disclosures offer reference points for how adjacent products are adopted and expanded. Their customer cases make those comparisons more concrete.

- **Tidio** helps frame the commerce question. How much of an existing helpdesk’s customer base adopts AI for new workflows such as order tracking and merchant support? [Rapyd case study](https://www.tidio.com/customers/rapyd/)
- **EvaluAgent** provides a QA and coaching comparison. Look at quality coverage, agent adoption, and whether the customer expands into additional modules. [Atos case study](https://www.evaluagent.com/case-studies/atos-average-handle-time/)
- **Cyara** brings in the testing side of customer experience. Ask whether monitoring and testing tools can cover AI agent conversations in addition to existing voice workflows. [AT&T case study](https://cyara.com/customers/att/)

## Operating metrics

| Metric | Calculation |
|---|---|
| ARR bridge | Beginning annual recurring revenue (ARR) + ARR from new customers + expansion ARR − contraction ARR − churned ARR |
| Net revenue retention | Ending ARR from the starting customer cohort ÷ starting ARR for that cohort |
| Cost per successful resolution | Attributable support and technology costs ÷ cases resolved under a defined quality threshold |
| Contribution margin per automated resolution | Revenue per resolved interaction − variable inference, telephony, integration, and runtime costs per resolved interaction |
| Incremental CX ROI | (Labor savings + incremental gross profit − implementation and software costs) ÷ implementation and software costs |

Compare matched customer cohorts over the same period. Check customer satisfaction and escalation rates alongside cost per resolution. Public disclosures are historical, and vendor-reported outcomes are unaudited.
