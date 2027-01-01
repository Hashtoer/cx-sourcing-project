# Applied AI in Customer Experience

A growth-equity market map and sourcing dashboard for business-to-business customer experience (CX) software. The January 1, 2027 research snapshot covers 22 companies across enterprise CX agents, commerce CX, voice AI, and agent assist and quality assurance.

## Explore the dashboard

Open [dashboard.html](dashboard.html) directly in a browser. The dashboard runs offline with embedded data. External source links require an internet connection.

- Use the pipeline buttons to browse 10 diligence leads, two watchlist companies, five competitive benchmarks, three PeakSpan portfolio comparators, and two companies tracked for M&A.
- Search by company, customer, or workflow. Filter by segment and sort by pipeline, score, or company name.
- Open a company to see its customer and financing evidence, score breakdown, lane rationale, and next diligence question.
- Star companies to build a shortlist. The browser retains it where local storage is available. The CSV export includes the active filters and shortlist status.

Read the [research memo](research_memo.md) for the investment thesis, questions for the diligence queue, and the metrics used to evaluate deployments. The project is independent of PeakSpan Capital.

## Screening methodology

The score measures theme fit and the strength of the public evidence. Research lanes are assigned separately based on diligence priority, competitive relevance, portfolio relationships, and transaction status. The default dashboard view sorts by lane, then by score within each lane.

| Score component | Points |
|---|---|
| Theme proximity | Direct 30, adjacent 20 |
| Customer evidence | Named and quantified 30, named and qualitative 20, anonymous and quantified 10, unverified 0 |
| Deployment specificity | Documented workflow 10, product description only 0 |
| Capital context | Disclosed amount of $15–50M 20, other disclosed amount 10, source without a round amount 5, no source 0 |
| Capital-source year | 2025–27 10, 2022–24 5, older or unknown 0 |

The $15–50M band is a research scoring input. The data labels historical financing rounds and disclosed portfolio investments by type. The capital-source year records the year of the cited disclosure when available. See [screener.py](screener.py) for the implementation.

Customer outcomes are reported by vendors or investors, and measures such as resolution rate and call volume can use different denominators. Historical financing and transaction records establish context for follow-up. Verify current ownership, financing plans, and portfolio overlap before outreach.

## Maintain the research

1. Update [data/companies.csv](data/companies.csv) with the customer or financing evidence, its source URL, and the rationale for any lane change.
2. Rebuild the dashboard and [scored CSV](data/screened_companies.csv). The build uses the [HTML template](dashboard_template.html) and requires Python 3.10 or later. It uses the standard library.
3. Run the tests to verify the dataset, scoring, and generated output.

Run these commands from the project folder.

```sh
python3 screener.py
python3 -m unittest discover -s tests -v
```

With Node.js installed, run `node tests/test_dashboard.js` to check the dashboard's filtering, company details, shortlist state, and CSV handling.
