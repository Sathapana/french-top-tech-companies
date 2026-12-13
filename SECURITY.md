# Security

Only what runs from `main` is supported: the site at
https://french-top-tech-companies.vercel.app, its JSON under `/api/v1/` and the MCP
server at https://french-top-tech-companies.vercel.app/mcp. There are no other
versions to patch.

To report a vulnerability, open a private report at
https://github.com/Sathapana/french-top-tech-companies/security/advisories/new
rather than a public issue. You should get an answer within a week.

The MCP server takes no sign-in and stores nothing about the person using it;
the site publishes companies and counts of postings, never anything about a
person. A way to read anything private through either is in scope.
