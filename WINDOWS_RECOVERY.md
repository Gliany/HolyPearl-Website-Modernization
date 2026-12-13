# Windows recovery handover · Mission 01

**Start here on the authorized local Windows computer.** OPS leads T03. Check [#14](https://github.com/Gliany/HolyPearl-Website-Modernization/issues/14) for the most recent result before acting. On 13 December 2026, G0 passed and T03 remained pending. No backup was generated, downloaded, transferred or restored in the handover session.

## First action on Windows

Before explicit T03 authorization use only public evidence, harmless local capability checks and synthetic fixtures on the authorized machine. Request any missing authority once. Confirm that browser, filesystem and PowerShell access refer to the intended computer. A remote browser connected to a cloud shell is insufficient. Use local software for private operations. Never load an archive, SQL content, signed link, credential, file list or private console output into a model. If tools cannot keep the operation local, prepare the safe steps and hand only the sensitive interaction to the authorized person.

### Preflight and one approval request

The operator and custodians privately confirm written scope, destination, primary and alternate access, independent key custody, permitted local automation, maximum point age, retention, cleanup and expiry. Only authorized humans handle private approvals, keys, sign-in, MFA and independent custody attestations. Run the following private checks only within that authorization. OPS may automate approved local steps with the operator’s authority if sensitive inputs and outputs stay exclusively on the approved device and vault. Return sanitized outcomes only.

- Verify G0 evidence in [#7](https://github.com/Gliany/HolyPearl-Website-Modernization/issues/7), prior T03 receipts and no competing operator. Have the operator verify the private authorization and provide a sanitized scope confirmation. Check scope, allowed sites, operators, destination, access expiry and stop authority.
- Use an approved signed-in browser, PowerShell with Get-FileHash, current trusted archive tester supporting gzip and tar or the actual supplied format, encrypted private work volume, and an approved independent offsite vault client. Confirm versions, access rights, free space for both archives, verification copies and temporary files, and an encrypted browser download and temporary location. Do not install software or change host security settings without authority.
- Confirm file permissions restrict local access, the working directory is outside Git, ordinary Downloads and automatic sync folders, and the vault supports encryption, MFA, audit logs and independent key recovery. Require public sharing to be off. Do not place unencrypted working files in a shared folder. Treat vault access, key management and cleanup as private operations.
- Check the site switcher, identify Production and its linked Staging privately and verify authorized access to Jetpack Backup for each. Use separate destinations and receipts. No new account, token, connection or security change is implied. Maintain separate identities for custodians.
- Defaults accepted in principle — each latest completed point at most 24 hours old at capture, 30 days of encrypted rehearsal retention, no unexplained loss relative to each point. Use an owner-confirmed local window, timezone and expiry. A previously proposed date does not grant access. Historical commerce retention is separate.

If any details are missing, ask once privately for the approved vault and encrypted working location, primary and alternate custodians, authorized operator, independent security and key reviewer, access window and explicit T03 approval. After authorization verify both custodians can retrieve and decrypt through the approved key process. Confirm the incident lead and cleanup authority. Do not request passwords or keys in chat.

> Suggested private authorization — I authorize T03 only for both sites on the approved Windows device during the recorded window. The named operator and approved local automation may inspect the component and table inventory read-only, download the selected full Jetpack archives, transfer them to the approved encrypted vault and perform local and independent retrieval checks. No restore, site change, migration, supplemental export or plugin action.

## T03 · Capture and verify each source separately

1. Record the authorization reference privately. Check and claim T03 under #14. Start with one site. Record a unique run ID, environment, site identity, UTC capture time, timezone and selected point. Never overwrite a previous attempt. Recheck the second site's identity independently.
2. From the authorized source inventory obtain expected components, database tables, storage mode, versions and relevant counts without altering the site. Account for settings, menus, snippets, redirects, jobs, plugins, themes, uploads and custom tables. Identify platform-managed components and reinstall requirements. Jetpack can omit tables outside the site prefix or without a unique key. If coverage cannot be established, leave acceptance blocked and request a narrow supplemental decision.
3. In the selected site's dashboard open Jetpack → Backup. Choose the latest eligible finished point. Check warnings, freshness and source. Use **Download backup**, all available components, then **Generate download** and **Download file** into the protected local location. Never select Restore, Sync, Delete or a new backup job. If the link expires, recheck scope, point and existing job before regenerating. Keep the link private.
4. Wait for a finished file with stable nonzero length and no partial download. Compare expected bytes if supplied. Test the full archive stream locally using the trusted tester, including both gzip and inner tar when applicable. Check the exit result and expected SQL files, incremental SQL parts, wp-content components and original media against the independent inventory. A listing or matching hash alone cannot establish completeness. Do not import, execute or open site content. Stop on errors, unexpected paths, links escaping the destination, ambiguous table coverage or unexplained gaps.
5. Record byte length and SHA-256 privately. Compare any provider digest if available. Use the vault's approved encrypted transfer with a new immutable or versioned object per run. Verify upload completion. Each custodian independently retrieves and decrypts the remote object into a new protected location using separate access. Bypass cached local copies. Compare each recovered plaintext archive to the original by length and SHA-256. Never put a passphrase in command arguments or logs.
6. Repeat with the other site. SEC independently checks both manifests and custody evidence. Retain archives under the approved retention policy. Remove temporary working copies only under the approved disposal procedure after sign-off. Record unresolved cleanup. Preserve the last verified recovery set.

### Local comparison only

After authorization, run in a private local PowerShell session with three distinct, completed plaintext file paths supplied privately as variables. Repeat for each site. This check performs no extraction, transfer or restore. Keep errors local. It cannot prove who retrieved a copy or whether source coverage is complete.

```powershell
function Test-HolyPearlRecoveryCopies {
    [CmdletBinding()]
    param(
        [Parameter(Mandatory)][string]$Original,
        [Parameter(Mandatory)][string]$PrimaryReadback,
        [Parameter(Mandatory)][string]$AlternateReadback
    )
    $ErrorActionPreference = 'Stop'
    $files = foreach ($path in @($Original, $PrimaryReadback, $AlternateReadback)) {
        $item = Get-Item -LiteralPath $path -Force
        if ($item -isnot [System.IO.FileInfo] -or $item.Length -le 0 -or
            ($item.Attributes -band [System.IO.FileAttributes]::ReparsePoint)) {
            throw 'Expected a nonempty regular local file.'
        }
        $item
    }
    if (@($files.FullName | Sort-Object -Unique).Count -ne 3) {
        throw 'Use distinct files for the original and each readback.'
    }
    $hashes = foreach ($file in $files) {
        (Get-FileHash -LiteralPath $file.FullName -Algorithm SHA256).Hash
    }
    if (@($files | ForEach-Object { $_.Length } | Sort-Object -Unique).Count -ne 1 -or
        @($hashes | Sort-Object -Unique).Count -ne 1) {
        throw 'Recovery copy mismatch. Stop and preserve evidence.'
    }
    'Readback comparison passed for this set only.'
}
Test-HolyPearlRecoveryCopies -Original $sourcePath -PrimaryReadback $firstPath -AlternateReadback $secondPath
```

Exercise first against harmless local fixtures. Identical copies must pass and a shortened, changed, empty, missing or repeated input must fail. The operator must also confirm truly independent vault retrievals and no hard-link aliases.

**T03 passes only with** both separate encrypted sets, correct source and time, verified component coverage, archive validation, two custody checks per set, matching readbacks, independent SEC review and a private receipt per set. A partial pass stays Blocked. Do not report a tested restore.

## T04 · Isolation, only after T03 and separate approval

Confirm the exact reversible Staging protection changes and capture before-state. Preserve all Staging-only work. Verify authorized admin access, anonymous denial and noindex independently. Test the authorized CLI or equivalent execution channel read-only. Compare distinct site identities and media manifests privately, accounting for environment-specific differences. Contain outbound operations. Reverse only approved settings on failure. Never use the linked Staging site as a disposable restore target.

Provision two distinct encrypted disposable VMs on an approved Windows host using an approved hypervisor. Match source WordPress, PHP and database versions and relevant extensions. Prepare trusted clean core and local database tooling before isolation. Use independent local credentials. Disconnect network adapters and disable shared folders, clipboard, cloud sync, live scheduling, mail, webhooks, payment and analytics delivery. Use a local browser inside each guest. Verify denied inbound and outbound access plus operator access using synthetic fixtures before any real data. SEC must verify isolation. Stop on any leak or missing control.

## T05 · Witnessed local recovery, only after T03, T04 and explicit restore approval

1. QA witnesses each rehearsal separately. Start the timer at vault retrieval. Verify the chosen archive against its sealed receipt. Supply a working copy to its corresponding offline VM via approved encrypted offline media. Keep the original unchanged.
2. Recheck isolation, target and empty database. Reject unsafe archive paths or links. Restore wp-content into a clean compatible installation. Import each table's base SQL then its corresponding ordered updates. Validate table prefix and storage mode. Resolve unsupported host-managed dependencies explicitly. Avoid any connection to the originals.
3. Set local-only configuration, credentials and addresses in the copy. Use a serialization-aware approach for necessary URL changes. Record allowed differences privately. Keep all outbound services blocked before the first request. Recheck local access without resetting source credentials.
4. Compare file hashes, content counts, status and visibility, catalog joins, media, settings, metadata, history coverage, menus and jobs to the frozen source. Verify local admin login, home, guide, representative catalog and draft protection. QA records elapsed time through signed validation and exceptions per source. Target 120 minutes per set and zero unexplained differences. Local success alone does not prove hosted restoration time.
5. On any failure, missed approved recovery time or unexplained discrepancy, stop, isolate the guest, preserve restricted evidence, notify SEC and the owner, and retry on a clean authorized target only. Dispose of working copies per approved policy. Never restore over Production or existing Staging.

## T06 · Separate read-only inventory

After T03 and explicit private inventory permission, MIG works from frozen copies only. Verify isolation before loading any database. Inventory all statuses, child joins, terms, attributes, slugs, SEO, duplicate and serialized metadata, custom tables, snippets and ordered media, including variation images. Compare both directions with independent source manifests. Recount each site independently. QA must verify every delta, no orphaned joins and zero unmapped fields. No conversion, edits or migration.

## Evidence and escalation

Keep private per-source receipts with run ID, operator, point, sizes, hashes, expected and observed components, storage version, access evidence, reviewer, exceptions, retention, cleanup and result. Post only a sanitized update under #14 following [AGENTS.md](AGENTS.md). State pass or fail per environment and the next authorized task. Do not publish raw evidence or private references that grant access.

For expiry, uncertain authorization, competing operators, custody failure, scope mismatch, corrupted files or disclosure, stop the affected work, quarantine local artifacts privately and escalate the precise blocker. Troubleshoot routine non-sensitive failures autonomously within the authorized window. Never lower controls, overwrite evidence or trigger a restore as a diagnostic.

References · [Jetpack downloads and local imports](https://wordpress.com/support/restore/download-backup/) · [Backup coverage and exclusions](https://wordpress.com/support/back-up-your-site/) · [Staging limits](https://wordpress.com/support/how-to-create-a-staging-site/) · [PowerShell file hashes](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.utility/get-filehash).
