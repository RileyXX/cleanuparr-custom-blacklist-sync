# Cleanuparr custom blacklist

A community-maintained Cleanuparr blacklist that allows selected common archive formats through Cleanuparr's Malware Blocker for Unpackerr, while retaining the rest of Cleanuparr's upstream blacklist and syncing upstream changes automatically.

This is not an official Cleanuparr project, and allowing an archive format does not make an archive or its contents safe.

## Contents

- [Purpose](#purpose)
- [How it works](#how-it-works)
- [Whitelisted archive patterns](#whitelisted-archive-patterns)
- [Configure Cleanuparr](#configure-cleanuparr)
- [Private torrent recommendation](#private-torrent-recommendation)
- [Workflow schedule](#workflow-schedule)
- [Maintaining this repository](#maintaining-this-repository)
- [Create your own repository](#create-your-own-repository)
- [Security notes and limitations](#security-notes-and-limitations)

## Purpose

This project provides a maintained Cleanuparr blacklist that allows common archive files to pass through Cleanuparr's Malware Blocker so they can be processed by [Unpackerr](https://github.com/unpackerr/unpackerr), while keeping the rest of Cleanuparr's upstream blocklist protections and automatically syncing future upstream changes.

Unpackerr monitors completed downloads and extracts supported archives for your *arr applications. This custom list is intended to avoid Cleanuparr blocking common archive volumes before Unpackerr can process them.

## How it works

GitHub Actions fetches the official [Cleanuparr blacklist](https://github.com/Cleanuparr/Cleanuparr/blob/main/blacklist), removes upstream entries matched by the glob rules in `whitelist`, and commits the generated `blacklist` when it changes.

The sync script (`sync.py`) performs checks before generating the output. Among other things, it verifies that the upstream list is a plausible size, that whitelist patterns match entries, and that important executable/script protections remain present. It reports which entries were removed and any whitelist patterns that currently match nothing.

Only upstream entries matching the configured archive patterns are removed. Other upstream entries are retained in their original order. The generated `blacklist` is the file to use in Cleanuparr; do not edit it by hand because the next sync will regenerate it.

## Whitelisted archive patterns

The whitelist is deliberately limited to common archive formats:

- **RAR:** `*.rar`, legacy `.r0`-`.r9` and `.r00`-`.r99` volume patterns.
- **ZIP/ZIPX:** `*.zip`, `*.zipx`, and legacy `.z00`-`.z99` volume patterns.
- **7-Zip:** `*.7z` and numbered split volumes such as `.7z.001` and `.7z.002`.

Modern multipart RAR names such as `.part01.rar` and `.part001.rar` end in `.rar`, so they are covered. Generic numbered files such as `.001`, ISO/IMG images, executables, scripts, and less common archive formats remain blocked.

Important: whitelist patterns are matched against entries in the upstream Cleanuparr blacklist, not directly against every downloaded filename. The generated list is a filename-pattern blacklist, not a content scanner.

The sync script checks that common executable/script protections (`*.exe`, `*.bat`, `*.cmd`, `*.ps1`, `*.scr`, and `*.lnk`) remain in the generated blacklist. It also reports whitelist rules that currently match no upstream entries.

## Configure Cleanuparr

Use this raw URL as the custom blacklist source:

`https://raw.githubusercontent.com/RileyXX/cleanuparr-custom-blacklist/main/blacklist`

After changing the generated list, allow Cleanuparr to refresh its source or trigger its refresh mechanism if your version provides one.

## Private torrent recommendation

If you use private trackers, configure Cleanuparr's **Malware Blocker** to ignore/skip blacklist checks for private torrents, where that option is available in your Cleanuparr version.

Private tracker downloads often need to reach 100% and remain available for seeding to satisfy tracker ratio and seed-time rules. Applying filename blacklists to those downloads can interfere with completion or seeding and may put your account at risk of a hit-and-run or ratio violation. Skipping blacklist checks for private torrents helps avoid that interference.

This setting is separate from the custom archive whitelist: the custom list allows common archive patterns generally, while the private-torrent setting prevents Malware Blocker from acting on private-torrent downloads based on its blacklist. Follow your tracker's rules and verify the exact setting available in your Cleanuparr version.

## Workflow schedule

The GitHub Actions workflow is located at:

`.github/workflows/sync.yml`

It currently has three ways to run:

1. **Scheduled:** automatically every six hours, at 17 minutes past the hour.
2. **Manual:** from the repository's **Actions** tab, select **Sync Cleanuparr blacklist**, then choose **Run workflow**.
3. **On push to the default branch:** a repository change also triggers the workflow. If the workflow itself commits a changed generated blacklist, that push can trigger one additional run; the next run exits without committing if the generated list is already current.

The current schedule is:

```yaml
schedule:
  - cron: "17 */6 * * *"
```

This is GitHub Actions cron syntax. The five fields are:

```text
minute hour day-of-month month day-of-week
  17    */6       *        *       *
```

So the scheduled times are **00:17, 06:17, 12:17, and 18:17 UTC** every day. GitHub's scheduled workflow times use UTC unless a timezone is explicitly configured. GitHub may delay scheduled runs during periods of high load, so these are target start times rather than a guarantee that a run starts at that exact minute.

### Change how often it runs

1. Open [`.github/workflows/sync.yml`](.github/workflows/sync.yml).
2. Edit the `cron` expression under `on.schedule`.
3. Commit the change to the repository's default branch. The updated schedule is then used for future scheduled runs.

Examples (all UTC):

| Desired frequency | Cron expression |
| --- | --- |
| Every hour | `0 * * * *` |
| Every 3 hours | `0 */3 * * *` |
| Every 6 hours (current) | `17 */6 * * *` |
| Every 12 hours | `0 */12 * * *` |
| Daily at 03:00 | `0 3 * * *` |
| Mondays at 03:00 | `0 3 * * 1` |

The minute field can be set to a value other than `0` to avoid scheduling exactly on the hour. GitHub documents a minimum scheduled interval of five minutes. See the [GitHub Actions schedule documentation](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows) for cron syntax, timezone support, and scheduling caveats.

**Public repository note:** GitHub automatically disables scheduled workflows in public repositories after 60 days without repository activity. If scheduled syncing stops after a long inactive period, check the Actions tab and re-enable the workflow if GitHub has disabled it.

## Maintaining this repository

| File | Purpose | When to edit |
| --- | --- | --- |
| `whitelist` | Glob patterns for upstream blacklist entries that should be excluded from the generated list. | When deliberately adding or removing an allowed pattern. |
| `sync.py` | Downloads the upstream list, applies whitelist patterns, validates important protections, and writes the generated output. | When changing sync logic or validation. |
| `.github/workflows/sync.yml` | Defines automatic, manual, and push triggers, plus the job that runs the sync script and commits changes. | When changing the schedule or workflow behavior. |
| `blacklist` | Generated custom blacklist consumed by Cleanuparr. | Normally do not edit manually; it is regenerated by the workflow. |
| `README.md` | Project documentation and maintenance instructions. | When project behavior or instructions change. |

### Updating the whitelist

1. Edit `whitelist` and add or remove a glob pattern, with a comment explaining why it is needed.
2. Review the pattern carefully. Remember that it matches upstream blacklist entries, not arbitrary archive contents.
3. Commit the change. A push to the default branch starts the workflow automatically.
4. Open the **Actions** tab and inspect the latest **Sync Cleanuparr blacklist** run. Review its log for removed entries, stale patterns, and validation errors.
5. Check the generated `blacklist` diff to confirm that only the intended entries were removed and other protections remain.

### Updating the upstream source or sync logic

The upstream source is the official Cleanuparr `blacklist` file linked in [How it works](#how-it-works). If its location or format changes, update `sync.py` and review its validation assumptions. Do not weaken the safety checks just to make a sync pass; investigate unexpected upstream changes first.

If a workflow run fails, open **Actions**, select the failed run, and inspect the logs. Common causes include an upstream download problem, an upstream format/size change, or a whitelist pattern that no longer matches. Fix the underlying issue, commit the change, and run the workflow manually to verify it.

## Create your own repository

You can use this project as a starting point for your own custom Cleanuparr blacklist, with your own whitelist patterns and schedule. The easiest approach is to create a GitHub repository from a copy of this repository, then configure and test it before adding its raw blacklist URL to Cleanuparr.

### 1. Create your repository

1. Sign in to GitHub and create a new repository under your account or organization.
2. Give it a descriptive name, such as `my-cleanuparr-blacklist`.
3. Choose **Public** or **Private**. A public repository makes the raw blacklist URL accessible to Cleanuparr without authentication. If you choose private, verify that your Cleanuparr setup can access the file; do not assume a private GitHub raw URL will work without credentials.
4. Copy the files from this project into your new repository, preserving their paths:
   - `whitelist`
   - `sync.py`
   - `blacklist`
   - `.github/workflows/sync.yml`
   - `README.md`
   
   You can use GitHub's **Use this template** feature only if the source repository has been configured as a template. Otherwise, use **Fork** (if enabled) or create a new repository and copy/download the files. If you fork, remember that your fork may remain linked to the original project; a separate repository is preferable if you want an independent setup.

### 2. Customize your whitelist

Open the `whitelist` file and replace the example rules with patterns you want your own generated blacklist to exclude.

- Keep one glob pattern per line.
- Lines beginning with `#` are comments.
- The script uses Python `fnmatchcase` matching against entries in the upstream Cleanuparr blacklist.
- Patterns do not scan archive contents and are not evaluated directly against every downloaded filename.
- Be conservative: every matched upstream entry is removed from the generated blacklist, so a broad pattern may disable more protection than intended.

For example, a personal whitelist might contain:

```text
# Example only: allow these upstream blacklist patterns
*.rar
*.zip
*.7z
```

These are examples, not a recommendation to use these exact rules. Choose patterns based on your own requirements and understand what each one matches. Review the workflow log after the first run to see the exact upstream entries removed.

### 3. Review the sync script's safety checks

Before relying on the automation, inspect `sync.py`. This copy includes validation assumptions designed for this repository, including a minimum upstream entry count, a requirement that at least one whitelist pattern matches, and checks that selected executable/script patterns remain blocked.

If you customize the rules for a different purpose, decide whether those checks still make sense. Do not remove safety checks casually. In particular, keep protections for executable and script types unless you have a well-understood reason and accept the risk. If you change the upstream source, update the source URL and any related validation to match its format.

### 4. Set your schedule and workflow permissions

Open `.github/workflows/sync.yml` and review:

- The `schedule` cron expression (see [Workflow schedule](#workflow-schedule)).
- The `push` branch filter. Change `main` if your repository uses a different default branch.
- The workflow's `permissions`. It needs `contents: write` to commit an updated generated blacklist back to the repository.

In your repository's GitHub settings, check **Settings → Actions → General → Workflow permissions**. The workflow must be allowed to write repository contents. If your organization restricts workflow permissions, an administrator may need to permit this. Do not grant broader permissions than necessary.

### 5. Run and verify the first sync

1. Commit the files to your new repository's default branch.
2. Open **Actions** and select **Sync Cleanuparr blacklist**.
3. If prompted, enable workflows for the repository.
4. Run the workflow manually, or let the push trigger start it.
5. Open the run and inspect the logs. Confirm that the upstream source was fetched, the whitelist rules matched what you expected, and validation passed.
6. Review the generated `blacklist` file in your repository. Confirm that the intended patterns were removed and unrelated upstream protections remain.
7. If the workflow cannot push its generated file, recheck the repository's workflow permissions and the `contents: write` permission in the workflow.

Do not configure Cleanuparr to use the new list until you have reviewed the first successful generated output.

### 6. Point Cleanuparr at your own raw file

The raw URL follows this format:

`https://raw.githubusercontent.com/YOUR-USERNAME/YOUR-REPOSITORY/YOUR-BRANCH/blacklist`

Replace the placeholders with your GitHub owner, repository name, and branch (commonly `main`). Use this URL as the custom blacklist source in Cleanuparr. If the repository is private, make sure you have a supported and secure way for Cleanuparr to authenticate; never put a personal access token directly in a URL that may be logged or shared.

### 7. Keep it maintained

After setup:

- GitHub Actions refreshes the list according to your cron schedule.
- Check the Actions tab occasionally for failed or disabled scheduled runs.
- Review changes to your `whitelist` and `sync.py` just as carefully as changes to the upstream blacklist.
- Revisit your rules when your needs change. Remove patterns you no longer need.
- Keep this README accurate if you change the workflow, source, script behavior, or file layout.

A copied repository does not automatically receive future improvements made to this original project. You are responsible for maintaining your own copy and reviewing upstream Cleanuparr changes.

## Security notes and limitations

- Allowing an archive extension does **not** make the archive or its contents safe.
- This blacklist is based on filename patterns; it is not antivirus software and does not inspect archive contents.
- A malicious file hidden inside an allowed archive may be extracted by Unpackerr and is not guaranteed to be detected or removed by Cleanuparr.
- Do not execute files extracted from untrusted downloads. Use appropriate endpoint protection or a separate malware-scanning process if you need content-level scanning.
- Only download from sources you trust. This project does not whitelist executables, scripts, disk images, or generic numbered files.
- This is a community-maintained customization. Review changes to the upstream list and this repository before relying on them.
