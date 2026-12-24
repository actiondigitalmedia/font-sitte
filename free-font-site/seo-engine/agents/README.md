# Agents

Branches:

- Site work: `seo/<site-id>/<date>-<topic>`
- Engine work: `engine/<topic>`

A pull request includes the site id, evidence with source and date, expected effect, risk, rollback, and adapter. A person merges. There is no auto-merge.

On this private GitHub Free repo, branch protection is unavailable. The convention is still pull request only. `CODEOWNERS` names `@actiondigitalmedia`. `pr-checks` must pass before a person merges.

Site agent branches may read sitemaps and URL inspection through `mcp-gsc`. Write tools stay denied.
