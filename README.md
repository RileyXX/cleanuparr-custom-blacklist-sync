# Cleanuparr custom blacklist

## Purpose

This project provides a maintained Cleanuparr blacklist that allows common
archive files to pass through Cleanuparr's Malware Blocker so they can be
processed by [Unpackerr](https://github.com/unpackerr/unpackerr), while keeping
the rest of Cleanuparr's upstream blocklist protections and automatically
syncing future upstream changes.

Unpackerr monitors completed downloads and extracts supported archives for
your *arr applications. This custom list is intended to avoid Cleanuparr
blocking common archive volumes before Unpackerr can process them.

This is a community-maintained customization, not an official Cleanuparr
release or a guarantee that an archive is safe.

## How it works

GitHub Actions fetches the official
[Cleanuparr blacklist](https://github.com/Cleanuparr/Cleanuparr/blob/main/blacklist)
every six hours, removes upstream entries matched by the glob rules in
`whitelist`, and commits the generated `blacklist` when it changes.

Only matching archive patterns are removed. Other upstream entries are kept,
including executable and script protections.

## Whitelisted archive patterns

The whitelist is deliberately limited to common archive formats:

- **RAR:** `*.rar`, legacy `.r0`-`.r9` and `.r00`-`.r99` volume patterns.
- **ZIP/ZIPX:** `*.zip`, `*.zipx`, and legacy `.z00`-`.z99` volume patterns.
- **7-Zip:** `*.7z` and numbered split volumes such as `.7z.001` and `.7z.002`.

Modern multipart RAR names such as `.part01.rar` and `.part001.rar` end in
`.rar`, so they are covered. Generic numbered files such as `.001`, ISO/IMG
images, executables, scripts, and less common archive formats remain blocked.

The sync script checks that common executable/script protections
(`*.exe`, `*.bat`, `*.cmd`, `*.ps1`, `*.scr`, and `*.lnk`) remain in the
generated blacklist. It also reports whitelist rules that currently match
no upstream entries.

## Private torrent recommendation

If you use private trackers, configure Cleanuparr's **Malware Blocker** to
ignore/skip blacklist checks for private torrents, where that option is
available in your Cleanuparr version.

Private tracker downloads often need to reach 100% and remain available for
seeding to satisfy tracker ratio and seed-time rules. Applying filename
blacklists to those downloads can interfere with completion or seeding and
may put your account at risk of a hit-and-run or ratio violation. Skipping
blacklist checks for private torrents helps avoid that interference.

This setting is separate from the custom archive whitelist: the custom list
allows common archive patterns generally, while the private-torrent setting
prevents Malware Blocker from acting on private-torrent downloads based on
its blacklist. Follow your tracker's rules and verify the exact setting
available in your Cleanuparr version.

## Configure Cleanuparr

Use this raw URL as the custom blacklist source:

`https://raw.githubusercontent.com/RileyXX/cleanuparr-custom-blacklist/main/blacklist`

## Update manually

Open **Actions → Sync Cleanuparr blacklist → Run workflow**. The workflow
also runs automatically every six hours; GitHub may occasionally delay
scheduled runs.

## Security note

Allowing an archive extension does not make the archive or its contents safe.
Only download from sources you trust, and keep appropriate endpoint and
content-scanning protections enabled. This project does not whitelist
executables, scripts, disk images, or generic numbered files.
