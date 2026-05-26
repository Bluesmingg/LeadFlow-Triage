# GitHub Upload Steps

This local repository is ready to publish.

Do not paste GitHub tokens into chat or commit them into this repository.

## Option A: GitHub CLI

Log in locally:

```powershell
gh auth login
```

Then publish from this repository root:

```powershell
gh repo create leadflow-triage --public --description "No-token lead intake automation demo that validates, deduplicates, scores, routes, and drafts follow-ups for human-reviewed SMB workflows." --source=. --remote=origin --push
```

If you prefer a private repository:

```powershell
gh repo create leadflow-triage --private --description "No-token lead intake automation demo that validates, deduplicates, scores, routes, and drafts follow-ups for human-reviewed SMB workflows." --source=. --remote=origin --push
```

Optional repo topics after publishing:

```powershell
gh repo edit --add-topic workflow-automation --add-topic lead-intake --add-topic ai-workflows --add-topic smb-automation
```

## Option B: Existing GitHub Repository

Create an empty repository on GitHub, then run:

```powershell
git remote add origin https://github.com/<your-user>/leadflow-triage.git
git push -u origin main
```

## Pre-Push Checks Already Done

- README was rewritten for GitHub/portfolio use.
- `.gitignore` excludes `.env`, private keys, databases, logs, and real client exports.
- Secret scan found no real tokens or credentials.
- Demo was rerun successfully with mock data.
- Initial git commit exists locally.
