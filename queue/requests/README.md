# Component requests

Read [Request a part](../../REQUEST_PART.md) before submitting a request or processing this inbox. The tool creates one JSON file per requested variant and keeps resolved requests here for future lookups.

From the electronics repository root, list open requests in submission order with PowerShell.

```powershell
Get-ChildItem queue/requests -Filter '*.json' |
  ForEach-Object { Get-Content -Raw -Encoding utf8 $_.FullName | ConvertFrom-Json } |
  Where-Object { $_.status -in 'queued', 'in_progress', 'blocked' } |
  Sort-Object requested_utc |
  Format-Table id, status, repo, description
```
