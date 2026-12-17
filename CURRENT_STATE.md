# HolyPearl · Mission 01

**17 December 2026 · G0, T03 and T06 accepted · Existing Staging only**

The owner accepted [G0](https://github.com/Gliany/HolyPearl-Website-Modernization/issues/7#issuecomment-7675801352). [PR #24](https://github.com/Gliany/HolyPearl-Website-Modernization/pull/24) merged as [d986941](https://github.com/Gliany/HolyPearl-Website-Modernization/commit/d98694105f1977cb82aae8f86a43c810c73810c2). The verified tree matches reviewed head 0ef639e. Both #7 and #14 stay open. The objective is standard WordPress publishing and no active WooCommerce dependencies by **31 December 2026**.

Use the [working instructions](AGENTS.md), [delivery results in #14](https://github.com/Gliany/HolyPearl-Website-Modernization/issues/14), [T03 evidence](https://github.com/Gliany/HolyPearl-Website-Modernization/issues/14#issuecomment-7680694687) and [recovery procedure](WINDOWS_RECOVERY.md). The existing WordPress.com Staging site is the development, migration and test environment. Preserve it in place. No local WordPress setup unless a concrete requirement cannot be met on Staging. Do not touch Production before final approval.

**Cycle 2** — [Archive reconciliation](https://github.com/Gliany/HolyPearl-Website-Modernization/issues/14#issuecomment-7711224204) accepted. Keep Staging private and its temporary outbound hold active. Recheck the dashboard notice, integration states and recovery point before further writes. [Dependency and reversal notes](DEPENDENCIES.md) and [route inventory](ROUTES.csv) record remaining checks. Finish private order and plugin-file verification inside the vault. Do not repeat downloads, sync databases or replay held jobs.

## What governs the work

Use the latest dated owner decision under [#14](https://github.com/Gliany/HolyPearl-Website-Modernization/issues/14) and the workflow in [#7](https://github.com/Gliany/HolyPearl-Website-Modernization/issues/7). Earlier plans are evidence for their dates. Recheck live state before acting. Report meaningful results once. Include revision, reviewer and rollback evidence for high-risk changes.

| Work | Boundary for this mission |
| --- | --- |
| T01–T02 · G0 | Completed and verified through #24. A new documentation change requires its own merge decision. |
| T03–T05 · G1 | Both local archives passed. Check hosted Staging access, outbound controls, preservation and rollback readiness before writes. |
| T06–T12 | Reconcile the complete source, secure history, verify Staging readiness and agree on routes and recovery limits before development. |
| T13–T21 | Build only after approval. Preview and validate the conversion in restricted Staging before retiring dependencies individually, core last. |
| T22–T32 | Require independent QA, SEO and security evidence, a timed Staging reversal, explicit Production decisions and post-release verification. |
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

On 14 December a read-only check confirmed the linked Staging site, active Jetpack Backup, and five completed points flagged restorable without warnings. The most recent pre-change check on 17 December confirmed a completed point at 10:17 UTC without warnings. No restore record or preflight result was returned. No restore was executed. A Staging sample counted 23 pages and 2 posts across published, draft, private, pending and scheduled states. These totals exclude products and are a cross-check only. Preserve every Staging-only item and its visibility. Staging was subsequently made private. Anonymous checks now return login screens for the tested pages and sitemaps, and HTTP 403 for both tested content APIs. Keep Staging-only privacy, email and sitemap controls out of Production.

Stage 1 cross-checks found 161 published parents (72 simple and 89 variable) and 5 drafts. The live check covered 352 variations of published parents. The accepted T06 archive reconciliation includes another 30 variations of draft parents, for 382 in total. All parent joins matched. Retain all 388 option values on the parent projections. The Store API omitted 19 direct category assignments confirmed in the admin list. Do not reconstruct taxonomy from public output. Use IDs for matching. Four variation images were absent from parent image sets. All 291 distinct catalog image IDs found across products, variations and categories resolved in the 450-attachment library. The frozen archives extended this to 297 media references with matching original bytes. Preserve six catalog metadata differences, environment-specific pages and attachments, and all 1,367 catalog taxonomy links. Reconcile two conflicting plugin paths per archive privately before relying on their payloads.

Full inventory, security clearance and tested rollback remain open. The release lead coordinates, security reviews disclosure, QA independently verifies the candidate and the owner controls each approval. Keep restricted findings and restore evidence private.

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

This is the handover snapshot. Read subsequent evidence on the linked issues before selecting work. Lead and reviewer are roles, not GitHub user assignments. A dependency passing never grants the next approval. Use the task-specific evidence below. A release failure requires the approved rollback for its stage.

| Task | Lead / review | Needs | Gate | Tracking | Status and acceptance evidence |
| --- | --- | --- | --- | --- | --- |
| T01 · Register Mission 01 | REL / SEC | None | G0 | [#7](https://github.com/Gliany/HolyPearl-Website-Modernization/issues/7) | Completed · registration on #7 and #14, reconciled in #24. |
| T02 · Recover the documentation base | REL / QA | T01 | G0 | [#7](https://github.com/Gliany/HolyPearl-Website-Modernization/issues/7) | Verified · #24 merged, matching tree on main. |
| T03 · Secure both recovery sets | OPS / self-check | T02 | G1 | [#14](https://github.com/Gliany/HolyPearl-Website-Modernization/issues/14) | Complete for local capture · [T03 evidence](https://github.com/Gliany/HolyPearl-Website-Modernization/issues/14#issuecomment-7680694687). Separate protected archives passed integrity, component and hash checks. No repeat download. |
| T04 · Protect existing Staging | OPS / SEC | T03 | G1 | [#14](https://github.com/Gliany/HolyPearl-Website-Modernization/issues/14) | Verified for scoped Staging work · Mail, HTTP, scheduled dispatch, webhook and payment safeguards. Mailchimp temporarily paused. No live delivery test. Keep protections in place. |
| T05 · Check Staging rollback availability | OPS / QA | T03 | G1 | [#14](https://github.com/Gliany/HolyPearl-Website-Modernization/issues/14) | Refreshed 17 Dec · Jetpack offered a completed Staging point without warnings before changes. No restore executed. Rehearse reversal in T26. |
| T06 · Reconcile catalog and Staging content | MIG / QA | T03 | G1 | [#14](https://github.com/Gliany/HolyPearl-Website-Modernization/issues/14) | Accepted · [T06 evidence](https://github.com/Gliany/HolyPearl-Website-Modernization/issues/14#issuecomment-7711224204). Both frozen inventories reconciled. Preserve differences in place. |
| T07 · Verify private history access | SEC / MIG | T06 | G1 | [#14](https://github.com/Gliany/HolyPearl-Website-Modernization/issues/14) | Partial · 41 legacy orders per T06 archive. Run [offline checks](vault_check.py) and validate a private sample on both protected copies. Synthetic tests passed. |
| T08 · Lock the URL inventory | SEO / WEB | T06 | G1 | [#14](https://github.com/Gliany/HolyPearl-Website-Modernization/issues/14) | Partial · [304 routes](ROUTES.csv). Verified 161 published product, 49 category and 63 tag paths on Staging. Check legacy rules, metadata and exceptional outcomes before freeze. |
| T09 · Validate the Astra fix on Staging | SEC / QA | T04, T05, T06 | G2 | [#10](https://github.com/Gliany/HolyPearl-Website-Modernization/issues/10) | Remediated on Staging · Astra update, three smoke checks and clean Jetpack rescan 17 Dec. Independent compatibility and security review pending. |
| T10 · Trace commerce dependencies | INT / CAT | T06 | G1 | [#14](https://github.com/Gliany/HolyPearl-Website-Modernization/issues/14) | Partial · [retirement sequence](DEPENDENCIES.md). Resolve two competing plugin payloads privately and confirm hidden overrides and consumers before sign-off. |
| T11 · Define publishing behavior | WEB / QA | T04, T08 | G1 | [#20](https://github.com/Gliany/HolyPearl-Website-Modernization/issues/20) | Approve blog discovery, navigation and current guide preservation. |
| T12 · Freeze the design contract | REL / SEC | T07, T08, T09, T10, T11 | G2 | [#14](https://github.com/Gliany/HolyPearl-Website-Modernization/issues/14) | Sign schema, scope, route policy and recovery limits before build. |
| T13 · Build the catalog plugin on Staging | CAT / WEB | T12 | G2 | [#14](https://github.com/Gliany/HolyPearl-Website-Modernization/issues/14) | Verify editor and rendering behavior on protected Staging without commerce dependencies. |
| T14 · Build conversion and reversal | MIG / CAT | T12 | G2 | [#14](https://github.com/Gliany/HolyPearl-Website-Modernization/issues/14) | Prove repeatable dry runs, conflict stops and exact inverse. |
| T15 · Prepare site and blog changes | WEB / SEO | T12 | G2 | [#20](https://github.com/Gliany/HolyPearl-Website-Modernization/issues/20) | Verify navigation, directions, contact and publishing on existing Staging. |
| T16 · Prepare integration shutdown | INT / SEC | T12 | G2 | [#14](https://github.com/Gliany/HolyPearl-Website-Modernization/issues/14) | Review dependency order, state capture and reversibility. |
| T17 · Create the independent harness | QA / SEO | T12 | G2 | [#14](https://github.com/Gliany/HolyPearl-Website-Modernization/issues/14) | Prove fixtures detect omissions, visibility errors and broken routes. |
| T18 · Preview the Staging migration | MIG / QA | T13, T14, T15, T16, T17 | G3 | [#14](https://github.com/Gliany/HolyPearl-Website-Modernization/issues/14) | Refresh the baseline. Repeat a no-write preview on Staging with no unexplained differences. Verify reversal logic before conversion. |
| T19 · Convert in place on Staging | MIG / OPS | T18, T05 | G3 | [#14](https://github.com/Gliany/HolyPearl-Website-Modernization/issues/14) | Recheck a current point and preserve newer edits. Apply only approved changes with before-images. No overwrite or sync. |
| T20 · Sign off before retirement | QA / SEO | T19 | G3 | [#14](https://github.com/Gliany/HolyPearl-Website-Modernization/issues/14) | Independently sign parity before any retirement. |
| T21 · Disable dependencies in order | CAT / OPS | T20 | G4 | [#14](https://github.com/Gliany/HolyPearl-Website-Modernization/issues/14) | Verify each approved Staging step with core last. No uninstall. |
| T22 · Run functional and data QA | QA / REL | T21 | G4 | [#14](https://github.com/Gliany/HolyPearl-Website-Modernization/issues/14) | Pass independent functional, data, accessibility and regression tests. |
| T23 · Certify SEO continuity | SEO / QA | T21 | G4 | [#14](https://github.com/Gliany/HolyPearl-Website-Modernization/issues/14) | Check all frozen routes and SEO outputs without exceptions. |
| T24 · Certify security and history | SEC / OPS | T21 | G4 | [#14](https://github.com/Gliany/HolyPearl-Website-Modernization/issues/14) | Verify security and private recovery with no exposure. |
| T25 · Freeze the release candidate | REL / QA | T22, T23, T24 | G4 | [#14](https://github.com/Gliany/HolyPearl-Website-Modernization/issues/14) | Freeze one reviewed candidate. Repeat tests after any change. |
| T26 · Rehearse reversal on Staging | OPS / QA | T25 | G4 | [#14](https://github.com/Gliany/HolyPearl-Website-Modernization/issues/14) | Time the approved journal reversal and replay on Staging. Verify all original and newer work. Stop on drift. No routine full-site restore. |
| T27 · Approve the release candidate | REL / SEC | T26 | G4 | [#7](https://github.com/Gliany/HolyPearl-Website-Modernization/issues/7) | Obtain final owner approval for the exact candidate before any Production access. |
| T28 · Verify Production prerequisites | OPS / QA | T27 | G5 | [#14](https://github.com/Gliany/HolyPearl-Website-Modernization/issues/14) | After final approval only, verify a fresh recovery point, reconcile drift and check rollback time. Never push the Staging database. |
| T29 · Convert Production under lock | MIG / QA | T28 | G5 | [#14](https://github.com/Gliany/HolyPearl-Website-Modernization/issues/14) | Require final approval, write lock, independent parity and rollback reserve. |
| T30 · Switch and verify Production | OPS / SEC | T29 | G6 | [#14](https://github.com/Gliany/HolyPearl-Website-Modernization/issues/14) | Only after owner accepts live parity. Validate before reopening. |
| T31 · Run the 24-hour review | QA / SEO | T30 | G6 | [#14](https://github.com/Gliany/HolyPearl-Website-Modernization/issues/14) | Verify 24-hour outcomes and new writes. |
| T32 · Decide acceptance at 48 hours | REL / QA | T31 | G6 | [#14](https://github.com/Gliany/HolyPearl-Website-Modernization/issues/14) | Record 48-hour owner acceptance or blockers. |
| T33 · Retire inactive files separately | CAT / SEC | T32 | G7 | [#14](https://github.com/Gliany/HolyPearl-Website-Modernization/issues/14) | Separate post-acceptance decision per environment. No data purge. |

### Target dates · December 2026

14–17 · Staging readiness, inventory, security and design in parallel where dependencies allow. 18–22 · Build and preview. 23–25 · Convert, verify parity, then disable dependencies on Staging. 26–28 · Independent testing, timed rollback and release decision. 29 · Target approved Production release. 30–31 · Check 24 and 48 hours after release. Delay release if unresolved risks remain.

### Recovery boundaries

Stop and preserve evidence on unexpected drift. Correct planning errors before resuming. Revert code or documentation only through reviewed changes. Quarantine incomplete backups. Restore configuration from a captured before-state under the corresponding authority. Reverse conversions through the approved per-record journal. Reverse dependency retirement in tested order, core before extensions. After reopening, inventory later writes before any reversal. Never overwrite new data with an older copy. Escalate exposure privately.
