# HolyPearl · Mission 01

**13 December 2026 · In progress · Documentation recovery**

The owner approved the transition to a standard WordPress content and blog site with no active WooCommerce dependencies by **31 December 2026**. G0 covers registration and preparation of the documentation change. Merge approval is separate. Site changes, backups, migration, plugin retirement and release remain outside this authorization.

## What governs the work

Use the latest dated owner decision under [#14](https://github.com/Gliany/HolyPearl-Website-Modernization/issues/14) and the workflow in [#7](https://github.com/Gliany/HolyPearl-Website-Modernization/issues/7). Earlier plans are evidence for their dates. Recheck live state before acting. Record the task, environment, revision, reviewer, findings, limitations, reversal and deployment status separately.

| Work | Boundary for this mission |
| --- | --- |
| T01–T02 · G0 | Recover one reviewed entry point from the sources below. Hold the merge for the owner. |
| T03–T05 · G1 | After T02 acceptance and explicit permission, prove separate recovery sets, isolation and witnessed restores for both environments. |
| T06–T12 | Reconcile the complete source, secure history, verify Staging readiness and agree on routes and recovery limits before development. |
| T13–T21 | Build only after approval. Preview and validate the conversion in restricted Staging before retiring dependencies individually, core last. |
| T22–T32 | Require independent QA, SEO and security evidence, a timed reversal, explicit Production decisions and post-release verification. |
| T33 · G7 | Physical uninstall requires a separate decision after acceptance. Keep unresolved removal criteria tracked in #14. |

## Preserved decisions

- Keep native Posts for articles, Pages for evergreen content, Astra and the Hebrew-first experience. Use one small site plugin for an informational catalog, separate from the one-time conversion tool.
- Preserve every product and child variation, including drafts and private states. Retain IDs, slugs, content, revisions, attributes, taxonomy relationships, metadata, ordered galleries, variation images and SEO. Do not deduplicate by title. Keep commerce history recoverable under restricted access.
- Retain article links, /store/, /product/, /product-category/ and /product-tag/ routes. Inventory aliases and agree on each former shopping URL before conversion. Earlier blanket redirects are on hold.
- Display options as information. Retain accessible phone contact and the Hebrew action **צרו קשר לפרטים נוספים** with item context. Remove prices, offers, stock messaging, buying controls, shopping endpoints and dependent jobs only after parity. Verify rendered pages, structured data, APIs, feeds and caches.
- Require repeatable previews, a reversible per-record journal and zero unexplained discrepancies. Refresh Production separately before any authorized release. Never copy the Staging database onto Production.

## Evidence and open checks

The 13 December review confirmed that WooCommerce remains active. The public inventory matched across both sites for 161 product paths, 42 category paths and 63 tag paths. These 266 paths exclude unpublished records, empty terms and other routes. They cannot establish complete data parity.

The current homepage is 3702. Retain the existing wedding, checking and catalog journeys. Recheck the Home link, rendered directions target at /contact/#store-map and legacy wishlist output. The September map check no longer establishes a pass. Verify contact behavior without sending a message. Analytics markup alone does not prove delivery.

Independent recovery, full variation reconciliation and Staging readiness remain unverified. Preserve content unique to each environment. The release lead coordinates, security reviews disclosure, QA independently verifies the candidate and the owner controls each approval. Keep restricted findings and restore evidence private.

## Evidence index and issue ownership

| Source | What carries forward |
| --- | --- |
| [PR #19 · 643e2cf](https://github.com/Gliany/HolyPearl-Website-Modernization/blob/643e2cf7d8ee5dcd5fe40bbbef7601bd097668b4/strategy/CONTENT-CATALOG-MIGRATION.md) | Preserve-all catalog contract. The old plugin totals and routing assumptions require revalidation. |
| [PR #21 · 17dd2e1](https://github.com/Gliany/HolyPearl-Website-Modernization/blob/17dd2e1a88c29b282f4678f1614fde4a0e5cc1c1/audits/issue-20/verification.md) | Only the [increment above #19](https://github.com/Gliany/HolyPearl-Website-Modernization/compare/643e2cf7d8ee5dcd5fe40bbbef7601bd097668b4...17dd2e1a88c29b282f4678f1614fde4a0e5cc1c1). Keep [#20](https://github.com/Gliany/HolyPearl-Website-Modernization/issues/20) open for journey regressions. |
| [PR #17](https://github.com/Gliany/HolyPearl-Website-Modernization/pull/17) and [PR #18](https://github.com/Gliany/HolyPearl-Website-Modernization/pull/18) | Historical inventory and performance evidence only. Selective retirement is superseded. Do not repeat prior cleanup. |
| [#10](https://github.com/Gliany/HolyPearl-Website-Modernization/issues/10) and [#11](https://github.com/Gliany/HolyPearl-Website-Modernization/issues/11) | Limit parallel work to blocking non-commerce dependencies and integration continuity. All commerce retirement belongs to #14. |
| [#22 checkpoint](https://github.com/Gliany/HolyPearl-Website-Modernization/issues/22#issuecomment-5635176271) | Preserve existing guides. Hold PR #23, new translations, redesign, hosting changes (#15–#16) and broad optimization (#8–#9, #12–#13). |

Earlier homepage overrides, access helpers and deployment packages are excluded. Do not merge the original branches as a batch. If a documentation error reaches main, propose a reviewed revert of the affected change and reassess any dependent work.
