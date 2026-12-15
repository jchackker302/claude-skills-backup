---
name: github-backup-procedure
description: Use when backing up, pushing, or managing Jayson's GitHub repos or skills from this PC: gh CLI login without admin rights, account check, staging skills, secret scan, commit, create repo, push, verify.
---

# GitHub Backup Procedure

## Accounts
- `jchackker301` = the account connected to the Claude app (screenshot shows it). Cloud sessions only see repos under this account.
- `jchackker302` = account used for the CLI backup repo `claude-skills-backup` (public).
- Before any push: `gh auth status` and confirm which account is active. Never assume.

## Login (no admin)
1. Install CLI for user only: `winget install --id GitHub.cli --scope user --silent`. Do NOT use machine scope (needs admin, fails with 0x80070020 or 1602 when an installer is open).
2. Open a NEW PowerShell after install (old tabs do not see new PATH). Or refresh PATH: `$env:Path = [Environment]::GetEnvironmentVariable('Path','User') + ';' + [Environment]::GetEnvironmentVariable('Path','Machine')`.
3. Login is browser device flow: run `gh auth login --hostname github.com --git-protocol https --web`. The one-time code goes to clipboard. The user must approve in browser; never approve sign-in for the user.
4. Check the account matches the user's choice: `gh auth status`. To switch: `gh auth logout --hostname github.com`, then login again.

## Stage skills
- Source: `%USERPROFILE%\.claude\skills`. Use names listed in `%USERPROFILE%\.claude\SKILLS-INDEX.md` that have a SKILL.md, plus any the user names.
- Exclude folders: `_archive`, `node_modules`, `chrome-profile`, `.git`, `__pycache__`.
- Exclude prefixes unless user says otherwise: `ducon`, `job-`, `aem`, `madam-reels` (client or personal work).
- Exclude binary media: mp4, mov, wav, mp3, png, jpg, gif, webp, psd, blend, zip, pdf, fonts, glb, fbx, exe, bin, and any file over 5 MB.
- Stage in the permanent clone `%USERPROFILE%\Documents\claude-skills-backup` (git repo, origin = jchackker302/claude-skills-backup). Copy each new or changed skill folder into it with robocopy, then remove the excluded files. Never stage in Temp.

## Secret scan (must pass before push)
Scan the staged folder for: `sk-proj-[A-Za-z0-9_-]{20,}`, `gho_[A-Za-z0-9]{30,}`, `ghp_[A-Za-z0-9]{30,}`, `AKIA[0-9A-Z]{16}`, `AIza[0-9A-Za-z_-]{35}`, `xox[baprs]-...`, `BEGIN ... PRIVATE KEY`.
- Hits inside `node_modules` or docs placeholders (`your-api-key`, `sk-proj-abc123...`) are false positives. Real hit = stop and ask the user.

## Commit and push
1. The clone already exists: skip init. Only for a brand-new repo: `git init -q -b main` and add `.gitignore` with `node_modules/`, `__pycache__/`, `*.log`.
2. `git -c user.name="<login>" -c user.email="<login>@users.noreply.github.com" commit -m "<message>" -m "Co-Authored-By: Claude Haiku 5.5 <noreply@anthropic.com>"`.
3. Create and push: `gh repo create <name> --public|--private --source . --remote origin --push --description "<text>"`.
4. Public vs private: ask the user if not stated. Default recommendation: private.

## Verify
- `git status -sb` shows `main...origin/main` with no ahead/behind.
- `git ls-files | Measure-Object` count matches the staged file count.
- `gh repo view <owner>/<name> --json url,visibility` shows the expected visibility.
- Report the repo URL and file count to the user.

## Known traps
- `winget` machine install fails with admin needed or 0x80070020 when an installer is busy. Use `--scope user`.
- Old terminal tabs keep the old PATH. Use a new tab.
- `gh repo list` returns nothing for an empty account. Check `gh api user --jq .login` before assuming repos are missing.
- Git prints LF/CRLF warnings on Windows. Harmless.
- HTTPS push fails with "could not read Username" until `gh auth setup-git` has run once.
- `Remove-Item` in a non-interactive shell can prompt and fail on empty folders. Add `-Confirm:$false`.


