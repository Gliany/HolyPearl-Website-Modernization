# HolyPearl · Mission 01

**13 December 2026 · G0 completed · T03 pending local Windows execution**

The owner accepted [G0](https://github.com/Gliany/HolyPearl-Website-Modernization/issues/7#issuecomment-7675801352). [PR #24](https://github.com/Gliany/HolyPearl-Website-Modernization/pull/24) merged as [d986941](https://github.com/Gliany/HolyPearl-Website-Modernization/commit/d98694105f1977cb82aae8f86a43c810c73810c2). The verified tree matches reviewed head 0ef639e. Both #7 and #14 stay open. The objective is standard WordPress publishing and no active WooCommerce dependencies by **31 December 2026**.

Start with [agent instructions](AGENTS.md), [the live delivery record](https://github.com/Gliany/HolyPearl-Website-Modernization/issues/14) and the [Windows recovery procedure](WINDOWS_RECOVERY.md). The owner chose a local Windows operator. G1 defaults are accepted in principle only. The current session did not initiate any backup, transfer, restore or website change. No G1 execution permission has been recorded at this checkpoint.

**Next** — OPS checks the approved local environment, vault, operator, custodians, independent key and security review, access limits and an explicit T03 window. Capture remains blocked until the owner confirms those details and authorizes T03. Previous dates are estimates. Separate backup options were observed on both dashboards. Coverage, custody, portability and recovery remain unproven.

## What governs the work

Use the latest dated owner decision under [#14](https://github.com/Gliany/HolyPearl-Website-Modernization/issues/14) and the workflow in [#7](https://github.com/Gliany/HolyPearl-Website-Modernization/issues/7). Earlier plans are evidence for their dates. Recheck live state before acting. Record the task, environment, revision, reviewer, findings, limitations, reversal and deployment status separately.

| Work | Boundary for this mission |
| --- | --- |
| T01–T02 · G0 | Completed and verified through #24. A new documentation change requires its own merge decision. |
| T03–T05 · G1 | With separate owner authorization for each operation, prove separate recovery sets, isolation and witnessed restores for both environments. |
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

## Task register

This is the handover snapshot. Read subsequent evidence on the linked issues before selecting work. Lead and reviewer are roles, not GitHub user assignments. A dependency passing never grants the next approval. Tasks after T03 are planned and unverified. A release failure requires the approved rollback for its stage.

| Task | Lead / review | Needs | Gate | Tracking | Status and acceptance evidence |
| --- | --- | --- | --- | --- | --- |
| T01 · Register Mission 01 | REL / SEC | None | G0 | [#7](https://github.com/Gliany/HolyPearl-Website-Modernization/issues/7) | Completed · registration on #7 and #14, reconciled in #24. |
| T02 · Recover the documentation base | REL / QA | T01 | G0 | [#7](https://github.com/Gliany/HolyPearl-Website-Modernization/issues/7) | Verified · #24 merged, matching tree on main. |
| T03 · Secure both recovery sets | OPS / SEC | T02 | G1 | [#14](https://github.com/Gliany/HolyPearl-Website-Modernization/issues/14) | Pending local execution · SEC must verify two complete encrypted sets and both custodians’ readbacks. |
| T04 · Isolate the test environments | OPS / SEC | T03 | G1 | [#14](https://github.com/Gliany/HolyPearl-Website-Modernization/issues/14) | Blocked · verify access controls, outbound isolation and reversibility. |
| T05 · Demonstrate restoration | OPS / QA | T03, T04 | G1 | [#14](https://github.com/Gliany/HolyPearl-Website-Modernization/issues/14) | Blocked · witness both timed restores and verify hashes and recovery limits. |
| T06 · Inventory every catalog row | MIG / QA | T03 | G1 | [#14](https://github.com/Gliany/HolyPearl-Website-Modernization/issues/14) | Blocked · approve read-only scope and reconcile every field and relationship. |
| T07 · Prove private history retrieval | SEC / MIG | T05, T06 | G1 | [#14](https://github.com/Gliany/HolyPearl-Website-Modernization/issues/14) | Prove restricted retrieval, retention and history reconciliation. |
| T08 · Lock the URL inventory | SEO / WEB | T06 | G1 | [#14](https://github.com/Gliany/HolyPearl-Website-Modernization/issues/14) | Freeze legacy paths, aliases, canonicals and expected outcomes. |
| T09 · Validate the Astra fix | SEC / QA | T04, T05 | G2 | [#10](https://github.com/Gliany/HolyPearl-Website-Modernization/issues/10) | Verify the approved Staging remediation and independent clearance. |
| T10 · Trace commerce dependencies | INT / CAT | T04, T06 | G1 | [#14](https://github.com/Gliany/HolyPearl-Website-Modernization/issues/14) | Map every commerce caller, job, integration and safe reversal. |
| T11 · Define publishing behavior | WEB / QA | T04, T08 | G1 | [#20](https://github.com/Gliany/HolyPearl-Website-Modernization/issues/20) | Approve blog discovery, navigation and current guide preservation. |
| T12 · Freeze the design contract | REL / SEC | T07, T08, T09, T10, T11 | G2 | [#14](https://github.com/Gliany/HolyPearl-Website-Modernization/issues/14) | Sign schema, scope, route policy and recovery limits before build. |
| T13 · Build the site plugin | CAT / WEB | T12 | G2 | [#14](https://github.com/Gliany/HolyPearl-Website-Modernization/issues/14) | Pass isolated rendering and editor tests without commerce dependencies. |
| T14 · Build conversion and reversal | MIG / CAT | T12 | G2 | [#14](https://github.com/Gliany/HolyPearl-Website-Modernization/issues/14) | Prove repeatable dry runs, conflict stops and exact inverse. |
| T15 · Prepare site and blog changes | WEB / SEO | T12 | G2 | [#20](https://github.com/Gliany/HolyPearl-Website-Modernization/issues/20) | Verify blog, navigation, directions and contact on a copy. |
| T16 · Prepare integration shutdown | INT / SEC | T12 | G2 | [#14](https://github.com/Gliany/HolyPearl-Website-Modernization/issues/14) | Review dependency order, state capture and reversibility. |
| T17 · Create the independent harness | QA / SEO | T12 | G2 | [#14](https://github.com/Gliany/HolyPearl-Website-Modernization/issues/14) | Prove fixtures detect omissions, visibility errors and broken routes. |
| T18 · Preview the migration | MIG / QA | T13, T14, T15, T16, T17 | G3 | [#14](https://github.com/Gliany/HolyPearl-Website-Modernization/issues/14) | Approve repeatable no-write preview with no unresolved conflicts. |
| T19 · Convert on restricted Staging | MIG / OPS | T18 | G3 | [#14](https://github.com/Gliany/HolyPearl-Website-Modernization/issues/14) | Approve separately, verify all records and keep rollback available. |
| T20 · Sign off before retirement | QA / SEO | T19 | G3 | [#14](https://github.com/Gliany/HolyPearl-Website-Modernization/issues/14) | Independently sign parity before any retirement. |
| T21 · Disable dependencies in order | CAT / OPS | T20 | G4 | [#14](https://github.com/Gliany/HolyPearl-Website-Modernization/issues/14) | Verify each approved Staging step with core last. No uninstall. |
| T22 · Run functional and data QA | QA / REL | T21 | G4 | [#14](https://github.com/Gliany/HolyPearl-Website-Modernization/issues/14) | Pass independent functional, data, accessibility and regression tests. |
| T23 · Certify SEO continuity | SEO / QA | T21 | G4 | [#14](https://github.com/Gliany/HolyPearl-Website-Modernization/issues/14) | Check all frozen routes and SEO outputs without exceptions. |
| T24 · Certify security and history | SEC / OPS | T21 | G4 | [#14](https://github.com/Gliany/HolyPearl-Website-Modernization/issues/14) | Verify security and private recovery with no exposure. |
| T25 · Freeze the release candidate | REL / QA | T22, T23, T24 | G4 | [#14](https://github.com/Gliany/HolyPearl-Website-Modernization/issues/14) | Freeze one reviewed candidate. Repeat tests after any change. |
| T26 · Rehearse the full reversal | OPS / QA | T25 | G4 | [#14](https://github.com/Gliany/HolyPearl-Website-Modernization/issues/14) | Time the isolated forward change, reversal and replay. |
| T27 · Convene go or no-go | REL / SEC | T26 | G4 | [#7](https://github.com/Gliany/HolyPearl-Website-Modernization/issues/7) | Obtain a documented go decision for that revision only. |
| T28 · Verify Production prerequisites | OPS / QA | T27 | G5 | [#14](https://github.com/Gliany/HolyPearl-Website-Modernization/issues/14) | Authorize separate Production prerequisites and verify final baseline. |
| T29 · Convert Production under lock | MIG / QA | T28 | G5 | [#14](https://github.com/Gliany/HolyPearl-Website-Modernization/issues/14) | Require final approval, write lock, independent parity and rollback reserve. |
| T30 · Switch and verify Production | OPS / SEC | T29 | G6 | [#14](https://github.com/Gliany/HolyPearl-Website-Modernization/issues/14) | Only after owner accepts live parity. Validate before reopening. |
| T31 · Run the 24-hour review | QA / SEO | T30 | G6 | [#14](https://github.com/Gliany/HolyPearl-Website-Modernization/issues/14) | Verify 24-hour outcomes and new writes. |
| T32 · Decide acceptance at 48 hours | REL / QA | T31 | G6 | [#14](https://github.com/Gliany/HolyPearl-Website-Modernization/issues/14) | Record 48-hour owner acceptance or blockers. |
| T33 · Retire inactive files separately | CAT / SEC | T32 | G7 | [#14](https://github.com/Gliany/HolyPearl-Website-Modernization/issues/14) | Separate post-acceptance decision per environment. No data purge. |

### Recovery boundaries

Stop and preserve evidence on unexpected drift. Correct planning errors before resuming. Revert code or documentation only through reviewed changes. Quarantine incomplete backups. Restore configuration from a captured before-state under the corresponding authority. Reverse conversions through the approved per-record journal. Reverse dependency retirement in tested order, core before extensions. After reopening, inventory later writes before any reversal. Never overwrite new data with an older copy. Escalate exposure privately.
