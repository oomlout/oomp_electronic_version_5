
param(
    [ValidateRange(1, 100000)][int]$BatchSize = 2500,
    [string]$Remote = "origin",
    [string]$PathsFile = "",
    [string]$ExpectedBranch = ""
)

$ErrorActionPreference = "Stop"

# Confirm we're inside a Git repository
git rev-parse --is-inside-work-tree *> $null
if ($LASTEXITCODE -ne 0) {
    throw "Not inside a Git repository."
}

# Identify the current branch
$Branch = (git branch --show-current).Trim()
if (-not $Branch) {
    throw "Cannot determine current branch."
}
if ($ExpectedBranch -and $ExpectedBranch -cne $Branch) {
    throw "Branch changed during the build. Expected $ExpectedBranch, found $Branch."
}

# Check for unfinished merges/rebases
$GitDir = (git rev-parse --git-dir).Trim()
if ((Test-Path "$GitDir/MERGE_HEAD") -or
    (Test-Path "$GitDir/rebase-merge") -or
    (Test-Path "$GitDir/rebase-apply")) {
    throw "Finish the current merge or rebase first."
}

# Make All passes an explicit list of completed outputs. Never fall back to
# staging the whole checkout, even for an empty checkpoint.
$Scoped = $PSBoundParameters.ContainsKey('PathsFile')
if ($Scoped) {
    if (-not $PathsFile) { throw "Missing checkpoint manifest." }
    $Files = @([IO.File]::ReadAllLines($PathsFile, [Text.Encoding]::UTF8))
    $StagedRaw = git -c core.quotepath=false diff --cached --name-only --no-renames -z
    if ($LASTEXITCODE -ne 0) { throw "Cannot inspect the staging area." }
    $Existing = @{}
    foreach ($Name in ($StagedRaw -split "`0")) {
        if ($Name) { $Existing[$Name] = $true }
    }
    foreach ($File in $Files) {
        if ($File -notmatch '^(parts|parts_source|navigation|kicad_libraries|helper|report)/' -or
            $File -match '(^|/)\.\.?(/|$)|[:\\]|//|/$' -or
            (Test-Path -LiteralPath $File -PathType Container)) {
            throw "Invalid checkpoint output path: $File"
        }
        if ($Existing.ContainsKey($File)) {
            throw "Output already has staged edits. Resolve before syncing: $File"
        }
    }
}

# Push existing commits first, so batching starts
# from a clean remote state.
Write-Host "Pushing existing commits..." -ForegroundColor Cyan
git push $Remote $Branch
if ($LASTEXITCODE -ne 0) {
    throw "Initial push failed. No files changed."
}

if (-not $Scoped) {
    # Manual mode includes everything in the checkout, including staged files.
    $Raw = & git -c core.quotepath=false ls-files `
        --modified --deleted --others --exclude-standard -z
    if ($LASTEXITCODE -ne 0) { throw "Failed to list changed files." }
    $Files = @($Raw -split "`0" | Where-Object { $_ -ne "" })
    $StagedRaw = & git -c core.quotepath=false diff --cached --name-only -z
    if ($LASTEXITCODE -ne 0) { throw "Failed to list staged files." }
    $Staged = @($StagedRaw -split "`0" | Where-Object { $_ -ne "" })
    $Files = @($Files + $Staged | Sort-Object -Unique)
}

$Total = $Files.Count

if ($Total -eq 0) {
    Write-Host "Nothing to commit. All done!" -ForegroundColor Green
    exit 0
}

$TotalBatches = [math]::Ceiling($Total / $BatchSize)
$CommittedBatches = 0

Write-Host "Found $Total files." -ForegroundColor Cyan
Write-Host "Processing $TotalBatches batches of up to $BatchSize files (commit + push per batch)."

# Ensure batching is strict even if something was already staged before running.
# This only resets the index (staging area), not working-tree file contents.
if (-not $Scoped) {
    git reset
    if ($LASTEXITCODE -ne 0) {
        throw "Failed to reset index before batch processing."
    }
}

for ($Start = 0; $Start -lt $Total; $Start += $BatchSize) {
    $End = [math]::Min($Start + $BatchSize, $Total)
    $BatchNumber = [int]($Start / $BatchSize) + 1
    $Batch = @($Files[$Start..($End - 1)])

    Write-Host ""
    Write-Host "========================================"
    Write-Host "Batch $BatchNumber / $TotalBatches"
    Write-Host "Files $($Start + 1) to $End of $Total"
    Write-Host "========================================" -ForegroundColor Yellow

    # Skip stale paths that no longer exist and are not tracked.
    $ValidBatch = $Batch
    if (-not $Scoped) {
        $ValidBatch = @()
        foreach ($File in $Batch) {
            if (Test-Path -LiteralPath $File) {
                $ValidBatch += $File
                continue
            }
            git ls-files --error-unmatch -- "$File" *> $null
            if ($LASTEXITCODE -eq 0) {
                $ValidBatch += $File
            }
            else {
                Write-Host "Skipping stale path: $File" -ForegroundColor DarkYellow
            }
        }
    }

    if ($ValidBatch.Count -eq 0) {
        Write-Host "No valid paths left in this batch."
        continue
    }

    $TempFile = [IO.Path]::GetTempFileName()
    try {
        $Pathspecs = ":(literal)" + ($ValidBatch -join "`0:(literal)") + "`0"
        [IO.File]::WriteAllBytes($TempFile, [Text.Encoding]::UTF8.GetBytes($Pathspecs))

        git add -A `
            --pathspec-from-file="$TempFile" `
            --pathspec-file-nul

        if ($LASTEXITCODE -ne 0) {
            throw "Git add failed while staging batch $BatchNumber of $TotalBatches."
        }
        $Names = git -c core.quotepath=false diff --cached --name-only --no-renames -z
        if ($LASTEXITCODE -ne 0) { throw "Cannot verify staged files." }
        $StagedCount = @($Names -split "`0" | Where-Object {
            $_ -and (-not $Scoped -or -not $Existing.ContainsKey($_))
        }).Count
        if ($StagedCount -gt $ValidBatch.Count) {
            throw "Batch $BatchNumber staged $StagedCount files, expected at most $($ValidBatch.Count)."
        }
        if ($StagedCount -eq 0) {
            Write-Host "No staged changes in this batch."
            continue
        }
        $Message = "Batch $BatchNumber of $TotalBatches - $StagedCount files"
        if ($Scoped) {
            git commit --only -m "Make All - $Message" --pathspec-from-file="$TempFile" --pathspec-file-nul
        } else {
            git commit -m $Message
        }
        if ($LASTEXITCODE -ne 0) { throw "Commit failed at batch $BatchNumber" }
    }
    finally {
        Remove-Item -LiteralPath $TempFile -ErrorAction SilentlyContinue
    }

    Write-Host "Pushing batch $BatchNumber..." -ForegroundColor Cyan
    git push $Remote $Branch

    if ($LASTEXITCODE -ne 0) {
        throw "Push failed at batch $BatchNumber. Stopping."
    }

    $CommittedBatches++
    $Percent = [math]::Round(($End / $Total) * 100, 1)
    Write-Host "Batch $BatchNumber pushed successfully. $Percent% complete." -ForegroundColor Green
}

Write-Host ""
Write-Host "ALL DONE! $Total files processed. $CommittedBatches batch commit(s) uploaded." -ForegroundColor Green
