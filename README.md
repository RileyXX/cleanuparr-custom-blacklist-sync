# Cleanuparr custom blacklist

This repository publishes a custom version of the official
[Cleanuparr blacklist](https://github.com/Cleanuparr/Cleanuparr/blob/main/blacklist).

## How it works

GitHub Actions fetches the official blacklist every six hours, removes upstream
entries matched by the glob rules in `whitelist`, and commits the result to
`blacklist` when it changes.

The generated blacklist is intended for use as a custom Cleanuparr blacklist.
It is community-maintained and is not an official Cleanuparr release.

## Whitelisted archive patterns

The whitelist is deliberately limited to common archive formats:

- RAR: `*.rar`, legacy `.r0`-`.r9` and `.r00`-`.r99` volume patterns.
- ZIP/ZIPX: `*.zip`, `*.zipx`, and legacy `.z00`-`.z99` volume patterns.
- 7-Zip: `*.7z` and numbered split volumes such as `.7z.001` and `.7z.002`.

Modern multipart RAR names such as `.part01.rar` and `.part001.rar` end in
`.rar`, so they are covered. The 7z split-volume rule matches three-digit
volume suffixes in upstream blacklist entries. Generic numbered files such
as `.001`, ISO/IMG images, executables, scripts, and less common archive
formats remain blocked.

The sync script checks that common executable/script protections
(`*.exe`, `*.bat`, `*.cmd`, `*.ps1`, `*.scr`, and `*.lnk`) remain in
the generated blacklist. It also reports whitelist rules that currently
match no upstream entries.

## Published URL

After a successful workflow run, use this URL:

`https://raw.githubusercontent.com/RileyXX/cleanuparr-custom-blacklist/main/blacklist`

## Run manually

Open **Actions → Sync Cleanuparr blacklist → Run workflow**.

## Important

A whitelist entry removes matching patterns from the upstream blacklist; it
does not mean that archive contents are safe. Continue using trusted download
sources and appropriate security precautions.
