# Cleanuparr custom blacklist and whitelist

A community-maintained set of Cleanuparr lists. The automation syncs both official upstream lists, removes selected archive patterns from the generated blacklist, and combines the official whitelist with this repository's custom whitelist entries.

This is not an official Cleanuparr project. Allowing an archive format does not make the archive or its contents safe.

## How it works

GitHub Actions runs `sync.py` on pushes to `main`, manually, and every six hours. The script fetches the official [Cleanuparr blacklist](https://github.com/Cleanuparr/Cleanuparr/blob/main/blacklist) and [Cleanuparr whitelist](https://github.com/Cleanuparr/Cleanuparr/blob/main/whitelist), then generates two files:

- **`blacklist`** — the official upstream blacklist with entries matching patterns in `custom-whitelist` removed.
- **`whitelist`** — the official upstream whitelist followed by entries from `custom-whitelist`, with duplicate patterns removed case-insensitively.

The generated files are committed automatically when either changes. Do not edit `blacklist` or the generated `whitelist` by hand; edit `custom-whitelist` instead.

The custom patterns serve two related purposes: they remove matching entries from the generated blacklist and are also added to the final whitelist. The official upstream whitelist is merged into the final whitelist, but it is not used to filter the blacklist.

The script checks that the upstream blacklist is a plausible size, that the upstream whitelist is not empty, and that at least one custom pattern matches the upstream blacklist. It reports custom patterns that currently match nothing. It does not enforce a separate required list of executable or script block patterns.

## Custom archive patterns

The current `custom-whitelist` is deliberately limited to common archive formats:

- **RAR:** `*.rar`, legacy `.r0`-`.r9` and `.r00`-`.r99` volume patterns. Modern multipart names such as `.part01.rar` end in `.rar`.
- **ZIP/ZIPX:** `*.zip`, `*.zipx`, and legacy `.z00`-`.z99` volume patterns.
- **7-Zip:** `*.7z` and numbered split volumes such as `.7z.001` and `.7z.002`.

Generic numbered files such as `.001`, ISO/IMG images, executables, scripts, and less common archive formats are not included in the custom whitelist.

Patterns are matched against entries in Cleanuparr's upstream blacklist, not directly against every downloaded filename. A broad custom pattern can remove more entries than intended, so review changes to `custom-whitelist` and the generated blacklist carefully.

## Configure Cleanuparr

Use the generated raw URLs as the custom blacklist and whitelist sources:

- **Blacklist:** `https://raw.githubusercontent.com/RileyXX/cleanuparr-custom-blacklist-sync/main/blacklist`
- **Whitelist:** `https://raw.githubusercontent.com/RileyXX/cleanuparr-custom-blacklist-sync/main/whitelist`

After a sync, allow Cleanuparr to refresh its sources or trigger its refresh mechanism if your version provides one.

## Private torrent recommendation

If you use private trackers, configure Cleanuparr's **Malware Blocker** to ignore/skip blacklist checks for private torrents, where that option is available in your Cleanuparr version.

Private tracker downloads often need to reach 100% and remain available for seeding to satisfy tracker ratio and seed-time rules. Applying filename blacklists to those downloads can interfere with completion or seeding and may put your account at risk of a hit-and-run or ratio violation. Follow your tracker's rules and verify the exact setting available in your Cleanuparr version.

## Workflow schedule

The workflow is `.github/workflows/sync.yml`. It runs:

1. **Scheduled:** every six hours, at 17 minutes past the hour.
2. **Manually:** from the repository's **Actions** tab, select **Sync Cleanuparr lists**, then choose **Run workflow**.
3. **On push to `main`:** repository changes trigger a sync. A workflow commit of changed generated lists can trigger one additional run; that run exits without committing if the outputs are already current.

Current schedule:

```yaml
schedule:
  - cron: "17 */6 * * *"
```

The target times are **00:17, 06:17, 12:17, and 18:17 UTC** every day. GitHub may delay scheduled runs during high-load periods.

To change the schedule, edit the cron expression in `.github/workflows/sync.yml` and commit the change. See the [GitHub Actions schedule documentation](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows) for syntax and scheduling caveats.

**Public repository note:** GitHub may automatically disable scheduled workflows in public repositories after 60 days without repository activity. If scheduled syncing stops, check the Actions tab and re-enable the workflow if it has been disabled.

## Maintaining this repository

| File | Purpose | Edit it? |
| --- | --- | --- |
| `custom-whitelist` | Your custom glob rules. These filter the generated blacklist and are added to the merged whitelist. | **Yes** — this is where custom rules belong. |
| `blacklist` | Generated upstream blacklist with matching custom entries removed. | No — generated by `sync.py`. |
| `whitelist` | Generated merge of the official upstream whitelist and custom entries. | No — generated by `sync.py`. |
| `sync.py` | Fetches upstream sources, applies custom rules, and writes both outputs. | Only when changing sync behavior. |
| `.github/workflows/sync.yml` | Defines triggers, permissions, and commits generated outputs. | When changing workflow behavior. |
| `README.md` | Project documentation. | Keep it aligned with changes. |

### Updating custom rules

1. Edit `custom-whitelist`; use one glob pattern per line. Lines beginning with `#` are comments.
2. Review each pattern. It matches upstream blacklist entries and can remove those entries from the generated blacklist.
3. Commit the change. The push to `main` starts the workflow.
4. Inspect the latest **Sync Cleanuparr lists** run in the Actions tab. Review removed entries and any custom rules reported as stale.
5. Review both generated files. Confirm that the blacklist only lost intended entries and the merged whitelist contains the upstream entries plus your custom entries without duplicates.

### Sync behavior and validation

- Upstream blacklist entries retain their upstream order and spelling, except entries matching custom rules are removed.
- The merged whitelist keeps official upstream entries first, then appends custom entries. Deduplication is case-insensitive and preserves the first occurrence's spelling and position.
- A blacklist with fewer than 100 unique patterns, an empty upstream whitelist, or zero custom-pattern matches causes the sync to fail rather than publish outputs.
- There is no longer a separate validation check requiring executable/script patterns to remain in the generated blacklist. The generated blacklist reflects the upstream list minus anything matched by your custom rules.

If a workflow fails, inspect its logs. Common causes include upstream download problems, unexpected upstream changes, or custom rules that no longer match. Fix the cause, then run the workflow manually to verify the result.

## Create your own repository

You can use this project as a starting point for your own custom Cleanuparr lists.

### 1. Create and populate the repository

1. Create a GitHub repository under your account or organization.
2. Choose **Public** or **Private**. A public repository makes raw files accessible to Cleanuparr without authentication. For a private repository, verify that your Cleanuparr setup supports authenticating to the raw files; do not assume it will.
3. Copy these files and paths into your repository:
   - `custom-whitelist`
   - `sync.py`
   - `blacklist`
   - `whitelist`
   - `.github/workflows/sync.yml`
   - `README.md`
4. If your default branch is not `main`, update the branch filters in the workflow.

### 2. Customize your rules

Edit **`custom-whitelist`**, not the generated `whitelist`. Use one glob pattern per line; lines beginning with `#` are comments. The script uses Python `fnmatchcase` to match your rules against entries in the upstream Cleanuparr blacklist.

For example:

```text
# Example only
*.rar
*.zip
*.7z
```

Every matching upstream blacklist entry is removed from your generated blacklist, and each custom rule is included in the merged whitelist. Be conservative: a broad pattern can disable more blacklist coverage than intended.

### 3. Review workflow permissions and schedule

Review `.github/workflows/sync.yml`:

- Change the cron expression if you want a different schedule.
- Ensure the push branch filter matches your default branch.
- Keep `permissions: contents: write`, which is needed for the workflow to commit generated files.

In GitHub, check **Settings → Actions → General → Workflow permissions**. The workflow must be allowed to write repository contents. Do not grant broader permissions than necessary.

### 4. Run and verify the first sync

1. Commit the files to your default branch.
2. Open **Actions** and select **Sync Cleanuparr lists**.
3. Enable workflows if GitHub prompts you to.
4. Run the workflow manually or let the push trigger start it.
5. Inspect the logs and review both generated `blacklist` and `whitelist` files.
6. Confirm that only intended blacklist entries were removed and that the final whitelist includes upstream and custom patterns without duplicates.

Do not configure Cleanuparr to use the generated files until you have reviewed the first successful output.

### 5. Configure Cleanuparr

Use the raw file URLs for your repository:

```text
https://raw.githubusercontent.com/YOUR-USERNAME/YOUR-REPOSITORY/YOUR-BRANCH/blacklist
https://raw.githubusercontent.com/YOUR-USERNAME/YOUR-REPOSITORY/YOUR-BRANCH/whitelist
```

Replace the placeholders with your GitHub owner, repository, and branch. Never put a personal access token directly in a URL that may be logged or shared.

### 6. Maintain your copy

Check Actions for failed or disabled runs, review changes to your custom rules and generated files, and update your documentation when you change the script or workflow. A copied repository does not automatically receive future improvements made to this original project.

## Security notes and limitations

- Allowing an archive extension does **not** make the archive or its contents safe.
- These lists are based on filename patterns; they are not antivirus software and do not inspect archive contents.
- A malicious file hidden inside an allowed archive may be extracted by Unpackerr and is not guaranteed to be detected or removed by Cleanuparr.
- Do not execute files extracted from untrusted downloads. Use appropriate endpoint protection or a separate malware-scanning process if you need content-level scanning.
- Removing the executable/script safety check means the sync script no longer independently verifies those entries. They remain blocked only if the upstream blacklist includes them and no custom rule removes them.
- This is a community-maintained customization. Review upstream and repository changes before relying on them.
