# Cleanuparr custom blacklist

This repository publishes a custom version of the official
[Cleanuparr blacklist](https://github.com/Cleanuparr/Cleanuparr/blob/main/blacklist).

## How it works

GitHub Actions fetches the official blacklist every six hours, removes only
the exact patterns listed in `whitelist`, and commits the result to
`blacklist` when it changes.

The generated blacklist is intended for use as a custom Cleanuparr blacklist.
It is community-maintained and is not an official Cleanuparr release.

## Whitelisted archive patterns

The current whitelist removes the official block patterns for multipart RAR
and ZIP archives (including the legacy `.r00`-style RAR volumes and
`.z00`-style ZIP volumes). All other upstream patterns remain blocked.

The sync script checks that common executable/script protections
(`*.exe`, `*.bat`, `*.cmd`, `*.ps1`, `*.scr`, and `*.lnk`) remain in
the generated blacklist. It also warns about whitelist entries that no
longer exist upstream.

## Published URL

After the first successful workflow run, use this URL:

`https://raw.githubusercontent.com/RileyXX/cleanuparr-custom-blacklist/main/blacklist`

## Run manually

Open **Actions → Sync Cleanuparr blacklist → Run workflow**.

## Important

A whitelist entry removes that exact pattern from the upstream list. It does
not mean that archive contents are safe. Continue using trusted download
sources and appropriate security precautions.
