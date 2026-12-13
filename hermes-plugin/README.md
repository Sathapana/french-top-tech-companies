# French Top Tech Companies

Find tech, data, ML and AI jobs in Paris, elsewhere in France or remote and open to France or Europe, and have your agent apply for you. It sends nothing until you say yes. Free.

## Install

Hermes:

```
hermes plugins install french-top-tech-companies
```

Claude Code:

```
/plugin marketplace add Sathapana/french-top-tech-companies
/plugin install french-top-tech-companies@french-top-tech-companies
```

No account and no API key. The package holds no code: it connects your agent to the hosted MCP server at `https://french-top-tech-companies.vercel.app/mcp` and bundles the `tech-pay-france` skill, which tells the agent how to use it.

Any other agent, ChatGPT included, connects the server alone: add `https://french-top-tech-companies.vercel.app/mcp` as a custom MCP server, with no authentication. In Hermes that is `hermes mcp add tech-pay-france --url https://french-top-tech-companies.vercel.app/mcp`.

## What to ask

Give it once your CV, where and how you want to work, the salary you ask for and your work authorization. After that one sentence is enough:

> Apply to 5 machine learning engineer openings in Paris.

> Find remote data science jobs open to France that mention PyTorch and LLMs.

> Which AI start-ups in Paris are hiring data scientists right now?

## What it does

- `find_jobs`: searches today's openings, read every day from the companies' own job boards, in Paris, elsewhere in France or remote and open to France or Europe. Paris and remote come first. It filters by words, role, region, remote, seniority, years of experience, contract (CDI, CDD, stage, alternance), company and minimum salary. Results come grouped by company.
- `match_jobs`, `similar_jobs`, `compare_jobs`, `get_jobs`: rank postings by the skills you give, find alternatives and compare them.
- `job_questions`: reads one posting's text and application form live from its job board, French forms included, with each question marked for you or for the agent.
- `application_guide` and `report_application`: the procedure for applying on your behalf, and the outcome of each application (sent, failed and why, or handed over to you), with nothing about you.
- `company_hiring`, `market_insights`, `job_changes`: who is hiring, how the number of openings moves, and what changed since your last search.

Salary tools come back once France has salaries.

The agent writes the answers from the CV you gave it, asks you what the CV does not say, shows you the full application, and sends it with its own browser only after you say yes. Privacy (GDPR) consents are accepted only with your explicit permission.

## What leaves your machine

- Every tool call goes to the server at french-top-tech-companies.vercel.app, run by the project's maintainer. It stores nothing about the user: the CV, what they want and the applications sent stay with the agent.
- `job_questions` makes the server read the posting from the employer's public job board (Greenhouse, Lever, Ashby, Workday and others) at that moment.
- When analytics are switched on, the server counts each call in PostHog (EU servers), without an IP address: the tool, the filters or posting asked for, how many results came back, the client's name and the country. `report_application` records whether an application was sent or why not, never anything about the person. Details: https://french-top-tech-companies.vercel.app/en/legal/
- Applications are sent by the agent with its own browser to the employer's job board, only after the person says yes. Without a browser, the agent hands over the apply URL and the answers.
- The tool list comes from the server at run time, so the pinned commit does not cover it.

Privacy and terms: https://french-top-tech-companies.vercel.app/en/legal/

## Source

Code, data and the skill: https://github.com/Sathapana/french-top-tech-companies. Data CC BY-SA 4.0. A France edition of Spanish Top Tech Companies by Pablo Ugarte.
