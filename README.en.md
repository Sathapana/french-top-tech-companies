<h1 align="center">Apply to thousands of tech jobs with your agent</h1>

<p align="center">Data, ML and AI first, Paris and remote first. Have your agent apply for you. Free.</p>

<p align="center"><a href="https://french-top-tech-companies.vercel.app/en/">french-top-tech-companies.vercel.app</a> · <a href="./README.md">🇫🇷</a> / <b>🇬🇧</b></p>

<p align="center"><a href="https://github.com/Sathapana/french-top-tech-companies/actions/workflows/ci.yml"><img alt="Tests" src="https://github.com/Sathapana/french-top-tech-companies/actions/workflows/ci.yml/badge.svg?branch=main"></a> <a href="LICENSE"><img alt="MIT licence" src="https://img.shields.io/badge/license-MIT-0000f2?style=flat"></a> <a href="https://github.com/Sathapana/french-top-tech-companies/commits/main"><img alt="Last commit" src="https://img.shields.io/github/last-commit/Sathapana/french-top-tech-companies?style=flat&color=0000f2"></a></p>

## Connect it

Paste this link into your agent's chat and it connects itself.

```text
https://french-top-tech-companies.vercel.app/mcp
```

No sign-up, no keys, nothing to install. It works with any agent that supports MCP: Claude Code, Codex, Cursor, Hermes, Grok, Instinct and the rest.

## How it works

Your agent does the work, you decide.

1. **Connect it.** One link in your agent. No sign-up, no keys, nothing to install.
2. **Ask it for jobs.** “Data scientist in Paris or remote”. It searches today's postings, Paris and remote first.
3. **Apply with your yes.** It fills in the form from your CV, asks you what it does not know and sends only when you approve.

For it to apply well, give it once your CV, where and how you want to work, the salary you ask for and your work authorization. After that one sentence is enough:

> Apply to 5 machine learning engineer openings in Paris.

> Find remote data science jobs open to France that mention PyTorch and LLMs.

## Questions

<details>
<summary>Is it free?</summary>

Yes. No sign-up, no keys and nothing to install: it is a link you add to your agent.
</details>

<details>
<summary>Which roles are there postings for?</summary>

Data, machine learning and AI first, and every other role the companies have open: engineering, product, design, sales, marketing and the rest.
</details>

<details>
<summary>Which companies are in it?</summary>

A hand-picked list in [data/companies.json](data/companies.json): AI start-ups, Paris tech, large groups in health, energy, materials, finance and consulting, and the French offices of big tech. Plus employers whose job boards post technical work open to France or Europe. A company missing? Open an [issue](../../issues/new/choose).
</details>

<details>
<summary>Where do the postings come from?</summary>

From the companies' own job boards, read every day: roles in Paris and France, or remote ones open to France or Europe. With no place asked, Paris (Île-de-France) and remote postings come first. Those you have already seen or applied to do not come back.
</details>

<details>
<summary>And salaries?</summary>

Not yet. This edition starts with jobs only; salaries reported for France on Levels.fyi come later, under the same rules as the original project (a figure only from 5 people or more, rounded to 1,000 €). Until then the salary tools are switched off.
</details>

<details>
<summary>Does it send applications without asking me?</summary>

No. It shows you the whole application and sends it only when you say yes. Privacy (GDPR) consents are yours to accept.
</details>

<details>
<summary>Does it make up answers?</summary>

No. It fills in what your CV says and asks you for the rest, all in one message. Opinion questions are yours to answer.
</details>

<details>
<summary>What data of mine is stored?</summary>

None. Your CV, your answers and your applications stay with your agent, in its memory or in a file such as `~/job-search.md`. Each call is only counted as an anonymous statistic.
</details>

<details>
<summary>What if my agent has no browser?</summary>

It sets one up when it is time to send and runs it in the background, with no window. Only if it cannot, it gives you the link and the answers to send it yourself. If a form asks for a CAPTCHA, it hands you the page. If a company emails a code, it reads it from your mail if you connect it, or asks you.
</details>

## For developers

<details>
<summary>MCP tools</summary>

The server is called `tech-pay-france`. Your agent picks the tool, you do not have to name it.

- `find_jobs` searches the day's open postings by text, role, region, workplace, level, years of experience, company and minimum salary. Regions are French régions (`IDF`, `ARA`, `OCC`...) or their names, a city (Paris, Lyon, Toulouse), `France` or `remote`. With no region, Paris and remote postings open to France rank first, then remote in Europe, then the rest of France; `location_match` says which.
  Require both technologies with `must_have: ["python", "pytorch"]`. Rank preferences with `nice_to_have`, exclude employers or keywords, and filter by language, posting age, contract (CDI, CDD, internship or alternance, freelance), schedule, visa sponsorship and office days. Use `compact: true` or `fields` and pass `next_cursor` as `cursor` with the same filters.
  A city with `workplace: "remote"` includes remote openings across France. Use `location_scope: "local"` to require the city or `"international"` to add European and global openings where eligibility in France needs checking.
- `match_jobs` lists which skills each posting mentions and which it omits. Send skills and preferences only. Your agent keeps your CV locally.
- `get_jobs` retrieves up to 25 postings by ID, `compare_jobs` compares up to 10 and `similar_jobs` finds alternatives.
- `check_jobs` and `application_requirements` check up to five forms for availability, questions and uploads.
- `job_changes` tracks additions, removals, reopenings and changes in pay or workplace. `company_hiring` and `market_insights` show up to 90 days of daily posting counts.
- `job_questions` reads a posting's application form live: each question, whether it is required and whether it is yours or the agent's to answer. It reads French forms too (titre de séjour, prétentions salariales, RGPD...).
- `application_guide` gives the procedure for applying on someone's behalf and the template for the notes the agent keeps.
- `report_application` records how each application went and what sending it took. It carries nothing about you.
- `list_filters` lists roles, regions, experience buckets and the data date.
- `salary_stats`, `top_companies`, `company_salaries` and `salary_benchmark` come back once France has salaries.

</details>

<details>
<summary>Server, data and code</summary>

- Streamable HTTP at `https://french-top-tech-companies.vercel.app/mcp`, no authentication, CORS open.
- The same server over stdio, with Node 22 or later and no dependencies: `node scripts/mcp-stdio.mjs`.
- The companies in [data.json](https://french-top-tech-companies.vercel.app/api/v1/data.json), the postings in [jobs.json](https://french-top-tech-companies.vercel.app/api/v1/jobs.json) and a summary in [llms.txt](https://french-top-tech-companies.vercel.app/llms.txt).
- Build it locally: `python scripts/site.py --seed`, then `node scripts/jobs.mjs` for the postings.

</details>

## Contributing

Pull requests are welcome, and so is an [issue](../../issues/new/choose) if you would rather talk it over first.

- [CONTRIBUTING.md](CONTRIBUTING.md): how to add a company and how to open a pull request.
- [Code of conduct](CODE_OF_CONDUCT.md): what is expected of everyone taking part.
- [SECURITY.md](SECURITY.md): how to report a security problem.
- [METHODOLOGY.md](METHODOLOGY.md) explains the rules and [docs/CONTEXT.md](docs/CONTEXT.md) why the code is the way it is.

## Credits, licence and disclaimer

A France edition of [Spanish Top Tech Companies](https://github.com/pugarte7/spanish-top-tech-companies) by Pablo Ugarte, whose crawler, MCP server and rules it builds on.

The code is [MIT](LICENSE) and the data in `data/` is [CC BY-SA 4.0](LICENSE-DATA).

An independent project, not affiliated with any of the companies. Postings are read from the employers' own job boards and can be out of date or already closed: check them there before you act. Nothing here is an offer or advice. If you want something removed or corrected, about a company or about you, open an [issue](../../issues/new/choose). Who is behind it and what data is processed: [legal notice and privacy](https://french-top-tech-companies.vercel.app/en/legal/).
