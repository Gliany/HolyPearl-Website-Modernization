# T10 · Commerce dependency map

**17 December 2026 · #14 · INT lead, CAT review · Partial.** Inventory before T04 on existing private Staging. No live Production access or retirement tests. Reconcile against T06 before signing off. Plugin activation alone cannot establish use, a conflict, external delivery or safe removal.

## Where commerce still appears

- **WordPress inventory.** Astra is active. Of 40 plugins, 39 were initially active, including the 12 commerce packages below. Beaver Builder Lite is inactive while Column Separator, Expandable Row, Toolbox and Ultimate Addons Lite are active. Preserve that state pending independent rendering tests.
- **Published content.** The 15 Pages and one Post returned default template fields. Four Pages and the Post contain `fl-builder/layout`. Three of those Pages contain `woocommerce_cart`, `woocommerce_checkout` and `woocommerce_my_account` respectively. A separate Page contains `yith_wcwl_wishlist`. Replace those four calls with approved T08 outcomes. Preserve revisions and visibility. Six Pages including Home reference the store, five of them also reference products. The Post references products and a product category.
- **Other records.** Across published, draft, private, pending and scheduled states, content search found four more unpublished Pages matching `fl-builder`. No product matched `woocommerce`, `yith`, `[product`, `fl-builder` or `woolentor`. Search excludes hidden builder settings and cannot clear variation metadata. Two published Elementor library records returned empty content. No ShopLentor template records surfaced.
- **Navigation.** Of 32 published classic menu items, 18 target 12 distinct product categories. Ten of the 17 primary items use that taxonomy. Rebind every reference by term identity, preserving hierarchy and order. Another menu links cart, checkout and wishlist. Resolve these alongside the five custom links. Verify the rendered Home target and all menu locations.
- **Earlier Staging evidence.** The 14 December homepage capture contains Astra cart markup and ShopLentor empty-cart and quick-view elements. It references WooCommerce, variation gallery, swatch and Mailchimp assets. Retest Home even when no commerce shortcode appears in its content.

## Proposed retirement sequence

Keep all packages in place through independent T20 parity and require G4 approval for T21. Prepare the replacement views and reversible settings in T13–T16. For each row capture the exact active state, package, settings, affected data and jobs privately. Execute one approved step at a time with outbound traffic held. Verify the listed result before proceeding.

| Order and owner | Active package and dependency | Action and pass condition | Restore under isolation |
| --- | --- | --- | --- |
| 1 · INT | Cart Abandonment Recovery for WooCommerce · checkout and mail | Disable capture and reminders. No new records or queued sends. | Restore rules and reconcile pending reminders without replay. |
| 2 · INT | Mailchimp for WooCommerce · audience sync | Disable store sync. No store scripts or queued exports. Preserve consent records. | Restore mappings and queue position. Block bulk resync. |
| 3 · INT | Meta for WooCommerce · catalog and events | Disable feed and commerce events. Verify no product export or pixel events. | Restore mappings and event settings with delivery paused. |
| 4 · INT | Google for WooCommerce · listings and sync | Disable store feed and jobs. Verify no refresh or product events. | Restore feed state and checkpoint without republishing. |
| 5 · INT | WooCommerce Tax · tax requests | Disable calculation service. Verify no requests or retries. | Restore settings and service binding, keeping calls blocked. |
| 6 · CAT | Checkout Field Editor for WooCommerce · checkout hooks | Disable after field definitions are preserved. No checkout form or hook errors. | Restore field definitions, ordering and conditions. |
| 7 · CAT | YITH WooCommerce Wishlist · shortcode and actions | Disable actions and replace page output. Verify no buttons, raw shortcode or orphan requests. | Restore page binding, content and actions. |
| 8 · CAT | ShopLentor · store widgets and quick view | Replace dependent layouts, then disable. Verify header, Home and listing without cart or modal. | Restore templates, widget assignments and module flags. |
| 9 · CAT | YITH WooCommerce Badge Management · product badges | Disable badge output. Verify no sale labels and preserve editorial labels. | Restore rules and product associations. |
| 10 · CAT | Variation Swatches for WooCommerce · option selector | Replace with accessible informational options. Compare every label and combination. | Restore attribute mappings and swatch settings. |
| 11 · CAT | Additional Variation Images Gallery for WooCommerce · child images | Replace gallery. Compare ordered media IDs, including child-only images. | Restore child image associations and gallery settings. |
| 12 · CAT / OPS | WooCommerce · types, routes, APIs, jobs and schema | Disable core last. Verify one catalog owner, intact publishing and no commerce runtime. | Restore matching core first, then dependencies in rehearsed reverse order. |

## Shared components and open checks

**Keep** Astra, native publishing, Elementor, accessibility, phone contact, backups, security and other non-commerce functions. Trace conditional PHP, widgets, CSS, AMP, SEO schema, Jetpack, analytics and campaign hooks individually. Replace only confirmed commerce calls. Check both cached and uncached output, feeds, structured data, APIs and logs. Confirm no prices, offers, stock, cart or purchase paths remain. Preserve Hebrew contact context, guide links and article access.

**Before closure** reconcile must-use loaders, overrides, snippets, widget and builder metadata, scheduler owners and failed retries, external contracts, webhooks and API consumers against restricted inventories. Retest T04 after plugin changes. Verify shared jobs remain functional and commerce jobs cannot restart. No plugin conflict has been proved or ruled out.

**Stop on drift, broken output, unintended traffic or data mismatch.** Hold writes and outbound actions. Follow the approved journal and routing reversal under lock, preserving later edits. Restore only affected components from captured state. Verify a single route owner and reconcile queues before any permitted restart. Rehearse and time this in T26. Physical removal requires a separate T33 decision. Never purge data.

## T04 and T09 · Live Staging checks, 17 December

Jetpack showed a completed restorable point at 10:17 UTC without warnings. Staging stays private. No enabled checkout gateway or configured WooCommerce webhook surfaced. Meta and Google showed onboarding. Mailchimp displayed past sync activity. Its 6.4 package supports direct cURL requests. OPS temporarily paused that connector without disconnecting its account or removing settings. The active count moved to 38 of 40. WooCommerce stayed active.

The temporary **HolyPearl T04 – Staging outbound hold** snippet matches only the Staging home and site hosts. It filters WordPress email, available gateways, webhook delivery and HTTP requests. It allows the site and specific WordPress and Jetpack service hosts over HTTPS. It restricts frontend resources and form submissions to the site, holds Action Scheduler automatic runners and filters the due cron list to core update checks. It does not delete the stored schedule. Dashboard checks exercised the mail, HTTP, cron and runner filter chains and verified gateway and webhook callback registration with synthetic inputs. Overdue jobs remained pending. No live email, purchase, webhook, manual queue run or external test was sent. This is application protection. Direct SDK calls, CLI runs, privileged admin traffic and independently operated platform services need separate checks if used. The hold also delays shared jobs and may suppress third-party fonts or widgets. Do not use this view as final visual or performance sign-off.

Astra alone was updated through WordPress. Home, store and a product returned at their original paths with main content, theme styles and no visible fatal errors. The store retained nine grid entries. Dynamic elements varied on load. Jetpack’s 15:42 UTC rescan completed at 100% without error and with zero current findings. The previous theme finding was marked fixed. Keep independent review open.

**Reversal.** Never copy the hold to Production. Before lifting it, stop test writes, inspect pending jobs and reconcile stale sends. Maintain independent isolation if a guard change is necessary. Only toggle the named snippet off when safe. Keep Mailchimp paused until its target and replay behavior are safe. Reactivation uses the installed package with its retained configuration. Do not reconnect or resync. For theme regressions preserve new edits and use a reviewed theme-only reversal from the pre-change point under restore authority. Avoid restoring a vulnerable version to public service.

## Runtime classifications

- **Keep** Code Snippets and the accessibility statement. Preserve the draft Home shell and **remove** obsolete Woo selectors only after parity. Keep the four inactive examples inactive.
- **Replace** the price filters with price-free native templates. Preserve the non-purchasable guard until cutover. Replace the cart and shop routing before retiring that snippet. **Disable** the translated sale badge after verifying no price, purchase or sale output remains. Five pre-existing snippets were active, four referenced WooCommerce. The temporary T04 control is separate.
- **Keep** the shared scheduler and SEO services. Of 29 pending actions before the hold, five belonged to AIOSEO and two to Action Scheduler. Two additional pending hooks appeared during verification, bringing the sample to 31. Keep the scheduler migration hook under review. **Disable** the Mailchimp GDPR refresh with its connector. Do not run stale actions.
- **Disable** Meta log processing, Google resubmission, YouTube order cache, campaign updates, daily notes and CartFlows summary mail with their owners. **Disable** WooCommerce order cancellation, cache refreshes, scheduled sales, daily admin work, telemetry, GeoIP, session and privacy cleanup, draft cleanup (two entries), log and rate-limit cleanup, fraud sessions, stale tokens and idempotency cleanup only after record preservation. Check new and failed jobs and native cron separately. Never bulk-clear a queue.
- **Keep pending validation** the editor, layout, CSS, font, caching, importer, backup, security, analytics, survey and marketing tools. Inspect PHP theme overrides, builder settings, API clients and consent integrations privately before retiring any related code. **Remove** dead presentation calls, shortcodes, widgets and obsolete shopping links only after verified replacement. Physical package deletion remains out of scope.

## T08 · Route and SEO contract

[304 unique paths](ROUTES.csv) include 161 published products, 49 categories, 63 tags, 15 pages, one article and 15 other endpoints or aliases. Published product and term links were read from Staging admin on 17 December. Six additional categories lack a historical HTTP result. Preserve empty terms and check their archive behavior. Exclude draft URLs from published inventories. Reconcile the five product drafts, nonpublic pages, four extra Staging guide routes and unique archive records privately before freeze.

Keep existing paths, encoded variants, pagination, internal links and canonical ownership. Preserve the single /shop/ 301 to /store/. The historic /cart/ temporary redirect went to Home and /checkout/ passed through /cart/. Keep the existing behavior during development. Decide final outcomes for these, /account/ and /wishlist/ before retirement. No blanket redirects. No new redirect is needed for unchanged paths. Check server rules, old slugs, query variants, AMP alternates, sitemaps and feed aliases against the restricted source. AIOSEO’s redirect UI was locked. That cannot exclude other rules. A blank response field means unknown. No live Production requests were made.

Preserve AIOSEO titles, descriptions, robots directives, social images and structured data. Review six metadata differences from T06 field by field. Replace commerce offer, price and stock markup with accurate informational markup. Check self-canonicals, breadcrumbs and noindex exclusions. Keep private Staging restrictions out of release.

## T07 and T10 · Vault-only verification

Use [the offline checker](vault_check.py) inside the existing encrypted workspace. Run once per archive and receipt with Python 3.9+ in a private terminal, no transcription. Use the default for relational checks, then --sample for private inspection by ordinal and --plugins for competing file fingerprints. Five synthetic test groups passed. Real archive validation is pending. T06 identified 41 legacy orders in each and two conflicting plugin paths per archive. It did not establish a safe file winner.

Compare both variants against the exact installed package version from a trusted source and the retained live inventory. Identify the loader and compare hashes privately. Treat unmatched files as unresolved. Do not extract over files, select by tar order, run recovered code or share private samples. Check orders, items, note links, refunds and customer references against preserved records. Reconcile exceptions and auxiliary payment records privately. Report aggregate pass or failure only.
