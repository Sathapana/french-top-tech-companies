# Contributing

Two ways in. Pick whichever you're comfortable with. Everyone taking part follows the [code of conduct](CODE_OF_CONDUCT.md).

## 1. Open an issue

Use [**Add a company**](../../issues/new?template=add-company.yml) for an employer that hires tech, data, ML or AI people in Paris, elsewhere in France, or remotely from France, and is not listed yet. Fill the form and the maintainer adds it.

## 2. Open a pull request

Pull requests are welcome for the code, the checks, the docs and the company list.

```bash
git clone https://github.com/Sathapana/french-top-tech-companies
cd french-top-tech-companies
```

Python 3.9 or newer and Node 22 or newer. Nothing else to install for the build and the tests.

### Adding a company

The France edition starts from a hand-picked list, with no salaries:

1. Add the employer to [`data/companies.json`](data/companies.json): `slug` (lowercase, dashes), `name`, `website`, `linkedin` (the company page URL, or `null`), `cities` (where it hires in France, Paris first when it does) and `sector`.
2. If you know where its postings are, add the careers page to [`data/careers.json`](data/careers.json) under the same slug: the board's URL, or an object with `"ats"`, `"board"` and, for a board shared with another listed company, `"shared": true`. Workday and SmartRecruiters boards take `"query": "France"` or `"country": "fr"`.
3. Rebuild: `python scripts/site.py --seed`.

`node scripts/boards.mjs` finds the job board of companies that have none in `data/careers.json` and writes `data/boards.json`; a hand edit there is undone by its next `--all`, so corrections go in `careers.json`.

A company is listed only with a website or a LinkedIn page, and only with work open to someone in France. Recruiters, aggregators and referrals-only boards are not employers: their postings are other companies'.

### Places

The crawler keeps a posting when it is in Paris or Île-de-France, elsewhere in France, or remote and open to France or Europe ([`lib/ats/ranking/location.js`](lib/ats/ranking/location.js)). City names that also exist elsewhere (Paris, Texas; Nice; Versailles, Kentucky) count only with a French signal. A posting's region is its French région (ISO 3166-2:FR: `IDF`, `ARA`, `OCC`...), read in [`api/_classify.js`](api/_classify.js).

### Before you push

```bash
python tests/test_pipeline.py
python scripts/site.py --seed && node tests/mcp.test.mjs
node tests/search.test.mjs && node tests/jobs.test.mjs && node tests/forms.test.mjs && node tests/readers.test.mjs
```

Label the pull request `patch` (fixes, copy, data, tooling), `minor` (something new and visible) or `major` (breaks whoever reads `data/`, the API or the MCP tools).

## Salaries, later

Salaries reported for France on Levels.fyi will come in a later phase, with the rules of the original project: only aggregates are published, from 5 people or more, rounded to 1,000 €; the rows themselves stay private. [docs/CONTEXT.md](docs/CONTEXT.md) holds the Levels.fyi traps to respect when that work starts. Until then the salary tools are off and no salary is stored.

## Removals

If you're at one of these companies and something is wrong, open an issue and it gets fixed or removed. No argument needed.
