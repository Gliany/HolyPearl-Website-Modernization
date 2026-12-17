# HolyPearl · Staging recovery and protected archives

**T03 is complete.** See [T03 evidence](https://github.com/Gliany/HolyPearl-Website-Modernization/issues/14#issuecomment-7680694687). Keep both encrypted archives and their private receipts unchanged. Use the existing WordPress.com Staging site for development, migration and testing. No local WordPress installation is planned. Consider one only if a specific technical obstacle cannot be addressed on Staging.

## T04 and T06 · Run together

- **OPS** verifies the selected site is the existing linked Staging site. Check restricted access and indexing separately. Verify mail, payment, webhook and scheduled integration safeguards before testing. Do not assume Staging is private. Never reset, recreate or sync either site.
- **MIG** uses the two protected archives read-only and compares current Staging with its own saved content. Recheck private hashes before use. Preserve drafts, private work, revisions, options, snippets, media, terms, product and variation IDs, metadata, URLs and all differences between environments. Check archive exclusions. Keep private history off Staging. Do not access live Production before final approval.
- Before any write, preserve a private baseline of affected records, settings and files, including newer edits since capture. Pause on unexplained differences. Compare actual IDs, content and relationships after changes. Counts alone are insufficient.

## T05 · Hosted rollback check

On 14 December 2026 the Staging backup service was active. Five recent completed points were marked restorable with no warnings. The latest checked point started at 10:32 UTC. No preflight outcome or restore record was available. This verifies point availability only.

Before a change, check Staging → Jetpack → Backup for a current eligible point, confirm operator access, site and covered components, and account for edits since that point. Stop if any affected data cannot be recovered. Record the point privately. Do not start a restore as a test.

## Rollback on existing Staging

1. Stop changes on unexpected results. Preserve newer work and compare with the baseline. Undo only the affected batch using the migration journal, prior code and captured settings. Re-enable WooCommerce before dependent extensions if reversing deactivation.
2. If targeted reversal cannot recover the site, preserve later edits and obtain restore authorization. In Staging → Jetpack → Backup confirm the correct Staging point, scope and target before restoring only required components. Never select Production. Reconcile later edits and verify content, URLs, media, visibility and outbound controls before resuming.
3. In T26 rehearse and time the approved conversion reversal and replay on Staging. Check for zero unexplained differences. A full hosted restore remains untested unless separately performed. Production requires final approval and its own current recovery point and reversal plan. Never push a Staging database.

[WordPress.com restore guidance](https://wordpress.com/support/restore/) · [Staging precautions](https://wordpress.com/support/how-to-create-a-staging-site/)

## Reference only · Future authorized Windows captures

1. **Protect the destination.** Use the owner-designated folder on the Windows computer. Confirm the browser and filesystem reach that device. Check space and write access. Use separate, uniquely dated Production and Staging folders. Limit access to the owner and necessary system accounts. Prefer existing encrypted storage. Keep downloads and temporary files private, outside sync folders, public shares and Git. Never change protection for an entire drive or overwrite an older copy. If the approved folder cannot be protected, stop and report the specific problem.
2. **Download one site at a time.** Verify the site identity and newest successful Jetpack point, preferably within 24 hours. Check warnings and existing jobs. In Jetpack → Backup select the appropriate point and Download backup with all components. Generate the download only if needed. Save directly into the protected destination. Do not select Restore or Sync. Never expose a download link, password or archive to an AI session.
3. **Check the result locally.** Wait for the download to finish. Verify a stable nonzero byte count, no partial files and matching provider size or checksum when supplied. Run a full integrity test with a trusted local archive tool for the actual format. For compressed tar, validate the compression stream and read the inner archive. Check for expected SQL data, uploads, themes and plugins without executing or importing anything. Unexpected gaps, errors, swapped sites or truncated files block that site's pass.
4. **Record a fingerprint.** In a local PowerShell session use the completed file path as the private variable $archivePath. Run `Get-FileHash -LiteralPath $archivePath -Algorithm SHA256`. Store each digest, size, point time, site label and test result in a small private manifest. Recheck the digest after any local copy or before reuse. A self-computed hash alone cannot establish source completeness.
5. **Finish once.** Repeat for the other site. Post one sanitized result on #14. Report each source as passed, failed or unverified and state the next action. If one fails, keep the good file, preserve prior backups and retry only the failed part safely. Keep paths, digests, table names, account information and logs private.

**Done for local capture** when both distinct full downloads are protected, archive tests and component checks pass, and both local hashes are recorded. No second operator, external storage, fixed window, VM provisioning or restore test is needed for this result. Do not upload copies or delete anything. Offsite redundancy and independent retrieval are deferred. Local integrity does not prove restore readiness.

[Jetpack downloads and local recovery](https://wordpress.com/support/restore/download-backup/) · [Backup exclusions](https://wordpress.com/support/back-up-your-site/) · [PowerShell file hashes](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.utility/get-filehash)
