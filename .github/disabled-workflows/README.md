# Workflows switched off in the France edition

These came with the Spain project and need its private data repository, its
Levels.fyi login or its listings (MCP Registry, ClawHub, Hermes' catalog,
weekly releases). GitHub runs only files in `.github/workflows/`, so they
stay here until the France edition has the same pieces of its own:

- `refresh.yml`, `weekly.yml`, `history.yml`, `verify.yml`: the salary phase
  (a Levels.fyi account, a private encrypted data repository, `DATA_KEY`).
- `remote.yml`: once `scripts/remote_boards.mjs` has run for France by hand.
- `listings.yml`, `registry.yml`, `release.yml`: once the France edition is
  published under its own name and address.

Move a file back to `.github/workflows/` to turn it on.
