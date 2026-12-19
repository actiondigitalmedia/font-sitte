# AI font assistant + preview renders

## Product goals

1. **Purpose finder** — user describes use case (“Y2K poster”, “wedding invite blackletter”, “SaaS dashboard”) → ranked font list from **our catalog only** (commercial-safe).
2. **Preview render** — download a **PNG** (canvas) showing sample text in the chosen face (woff2 already in catalog).

## Architecture (phased)

```mermaid
flowchart LR
  UI[web/ai.html] --> LITE[catalog-lite.json]
  UI --> MATCH[match engine]
  MATCH --> LLM[optional LLM API]
  UI --> CANVAS[Canvas + FontFace]
  LLM --> MATCH
```

| Phase | Where | What |
|-------|--------|------|
| **1 (now)** | Static Pages | Rule + keyword matcher on `catalog-lite.json`; canvas PNG export |
| **2** | Server route | LLM parses intent → JSON filters; key in **server secret** (Workers, publish-app, small API) |
| **3** | Optional | Image “scene” mocks (poster mockups) via image API — same server, rate-limited |

GitHub Pages **cannot** hold API keys safely. Phase 2 needs one of:

- **Cursor `publish-app`** — Node route `/api/match` with bound secret
- **Cloudflare Worker** — proxy to OpenAI/Anthropic
- **Your WordPress/API** — separate from static catalog

## Reuse for coupon site

Same pattern: static or WP front-end + **server** for AI/secrets; shared `memory-bank` agent runbooks.

## Env (Phase 2 only — never commit)

- `OPENAI_API_KEY` or compatible endpoint (server-only)
- Optional: daily quota per IP in KV

## Entry points

- Browse UI: header link **Font AI** → `/ai/`
- Future: custom domain root `/ai` as hero feature