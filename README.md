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

The whitelist supports glob matching against entries in the upstream blacklist:

- `*.r[0-9]` — legacy RAR volume patterns such as `.r0` through `.r9`.
- `*.r[0-9][0-9]` — legacy RAR volume patterns such as `.r00` through `.r99`.
- `*.z[0-9][0-9]` — split ZIP volume patterns such as `.z00` through `.z99`.
- `*.rar`, `*.zip`, and `*.zipx` — the corresponding archive filename extensions.

Modern multipart RAR names such as `.part01.rar` and `.part001.rar` end in
`.rar`, so they are covered by `*.rar`. The rules do not add broad exceptions
for generic numbered extensions such as `.001`, or for 7z archives.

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
