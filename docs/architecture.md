# Independent Application Architecture

Every application in the 150-venture portfolio (`A0`–`J14`) is an **independent third-party repository** — not a submodule of the Hub Work platform.

## Architectural Boundaries

1. **Zero shared UI shells:** Every application owns its own HTML templates, CSS design system, client-side JavaScript, editable SVG assets, copy, and swap-detection test suite.
2. **Headless runtime SDK:** Applications share only the public stdlib runtime [`hub-venture-runtime`](https://github.com/company-partner-demo-org/hub-venture-runtime) for WAL SQLite migrations, per-app cookie auth, integer-cent sandbox accounting, and HTTP serving.
3. **Operational intercompany bus:** The 313 directed intercompany edges (`150` primary + `163` cross-industry) operate strictly at the B2B operational layer (`266` internal, `40` editorial candidates off by default, `7` authenticated handoffs). Public cross-site linking is suppressed unless explicitly approved.
4. **Domain & release discipline:** Candidate domains in each venture's `domains.json` remain `owned: false` until registrar acquisition, trademark clearance, DNS/TLS verification, and explicit launch authorization. All previews emit `X-Robots-Tag: noindex, nofollow`.
