# applied ai in customer experience

a small, independent research project about where ai is actually being used in customer support. the jan 1, 2027 snapshot covers 22 companies across enterprise support agents, ecommerce support, voice ai, and agent assist and qa.

## open it

open [dashboard.html](dashboard.html) in your browser. it works offline. you only need internet to open the links to outside sources.

start with the diligence queue if you want the 10 companies flagged for a closer look. click a company to see its customer evidence, funding history, and the question worth asking next. star a few to make a shortlist, or export your current view as a csv.

want the reasoning behind the map? it’s in the [research memo](research_memo.md). the underlying records and source links are in [data/companies.csv](data/companies.csv).

## screening methodology

the score is out of 100. it gives more weight to companies that fit the theme and show a real customer workflow with a measurable result. the research lanes are assigned separately. by default, the dashboard groups companies by lane and sorts each lane by score.

| what gets scored | points |
|---|---|
| theme fit | direct 30, adjacent 20 |
| customer evidence | named and quantified 30, named and qualitative 20, anonymous and quantified 10, unverified 0 |
| deployment | documented workflow 10, product description only 0 |
| financing | $15–50m disclosed 20, other disclosed amount 10, source without an amount 5, no source 0 |
| financing source year | 2025–27 10, 2022–24 5, older or unknown 0 |

the funding figures are historical, and the outcome numbers come from the cited sources. a reported resolution rate and a call-volume figure tell you different things. check how each source measured the result before comparing them.

## update the data

edit [data/companies.csv](data/companies.csv) and include a source link when you add or change a claim. run this from the project folder with python 3.10 or newer.

```sh
python3 screener.py
python3 -m unittest discover -s tests -v
```

the script rebuilds the html and [scored csv](data/screened_companies.csv). if you have node.js, `node tests/test_dashboard.js` checks the browser-side logic.

the styling uses [neobrutalismcss 1.0.0](vendor/neobrutalismcss-1.0.0.css), bundled into the dashboard.
