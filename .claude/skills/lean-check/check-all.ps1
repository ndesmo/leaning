# Audit every Lean file that holds proofs (halfline_lt/HalflineLt and halfline_lt/Proofs): no
# errors, no sorry, standard axioms only. Exit code 0 only if every theorem is clean.
#
# Fast path (the default, used by CI): build the modules once with `lake build`, then check all
# theorems in a single Lean run that imports the built modules and prints their axioms. A sorry
# shows up as the axiom sorryAx, so it is caught by the axiom check. Nothing is compiled twice.
# -PerFile runs check.ps1 on each file instead (slower: it recompiles each file from source).
param([switch]$PerFile)
$ErrorActionPreference = 'Stop'
$elanBin = Join-Path (Join-Path $HOME '.elan') 'bin'
if (Test-Path $elanBin) { $env:PATH = $elanBin + [IO.Path]::PathSeparator + $env:PATH }
$root = Split-Path (Split-Path (Split-Path $PSScriptRoot -Parent) -Parent) -Parent
$proj = Join-Path $root 'halfline_lt'
$check = Join-Path $PSScriptRoot 'check.ps1'

$files = foreach ($lib in 'HalflineLt', 'Proofs') {
  $dir = Join-Path $proj $lib
  if (Test-Path $dir) { Get-ChildItem $dir -Recurse -Filter *.lean | Sort-Object FullName }
}
if (-not $files) { Write-Output 'No proof files found.'; exit 1 }

if ($PerFile) {
  $failed = @()
  foreach ($f in $files) {
    $rel = $f.FullName.Substring($proj.Length + 1) -replace '\\', '/'
    Write-Output "== $rel"
    & $check -File $rel
    if ($LASTEXITCODE -ne 0) { $failed += $rel }
  }
  if ($failed.Count -gt 0) { Write-Output "FAILED: $($failed -join ', ')"; exit 1 }
  Write-Output "ALL CLEAN: $(@($files).Count) files"
  exit 0
}

# Fast path. The same name rules as check.ps1: the file's first namespace, and every line that
# starts with `theorem` or `lemma`.
$modules = @()
$names = @()
foreach ($f in $files) {
  $rel = $f.FullName.Substring($proj.Length + 1) -replace '\\', '/'
  $modules += ($rel -replace '\.lean$', '') -replace '/', '.'
  $text = [System.IO.File]::ReadAllText($f.FullName)
  $ns = [regex]::Match($text, '(?m)^namespace\s+(\S+)').Groups[1].Value
  $prefix = if ($ns) { "$ns." } else { '' }
  $names += @([regex]::Matches($text, '(?m)^(?:theorem|lemma)\s+(\S+)') | ForEach-Object { $prefix + $_.Groups[1].Value })
}

$sw = [Diagnostics.Stopwatch]::StartNew()
Push-Location $proj
try {
  $build = @(& lake build @modules 2>&1 | ForEach-Object { "$_" })
  if ($LASTEXITCODE -ne 0) {
    $build | Select-Object -Last 40 | ForEach-Object { Write-Output $_ }
    Write-Output 'FAILED: lake build'
    exit 1
  }
  $sorryBuild = @($build | Where-Object { $_ -match "declaration uses 'sorry'" })

  $tmp = Join-Path ([IO.Path]::GetTempPath()) 'lean-check'
  New-Item -ItemType Directory -Force $tmp | Out-Null
  $audit = Join-Path $tmp 'AxiomAudit.lean'
  $body = (($modules | ForEach-Object { "import $_" }) + '' + ($names | ForEach-Object { "#print axioms $_" })) -join "`n"
  [System.IO.File]::WriteAllText($audit, $body + "`n", (New-Object System.Text.UTF8Encoding $false))
  $lines = @(& lake env lean $audit 2>&1 | ForEach-Object { "$_" })
} finally { Pop-Location }

$standardAxioms = @('propext', 'Classical.choice', 'Quot.sound')
function Test-StandardAxioms([string]$line) {
  if ($line -match 'does not depend on any axioms') { return $true }
  if ($line -notmatch 'depends on axioms: \[([^\]]*)\]\s*$') { return $false }
  $used = @($Matches[1] -split ',' | ForEach-Object { $_.Trim() } | Where-Object { $_ -ne '' })
  if ($used.Count -eq 0) { return $false }
  foreach ($a in $used) { if ($standardAxioms -cnotcontains $a) { return $false } }
  return $true
}
$errors = @($lines | Where-Object { $_ -match ': error' })
$axiomLines = @($lines | Where-Object { $_ -match 'depends on axioms|does not depend on any axioms' })
$bad = @($axiomLines | Where-Object { -not (Test-StandardAxioms $_) })

$errors + $sorryBuild + $bad | ForEach-Object { Write-Output $_ }
$ok = ($errors.Count -eq 0) -and ($sorryBuild.Count -eq 0) -and ($bad.Count -eq 0) -and ($axiomLines.Count -eq $names.Count)
if ($axiomLines.Count -ne $names.Count) {
  Write-Output "Expected $($names.Count) axiom reports, got $($axiomLines.Count)."
}
Write-Output ("{0}: {1} files, {2} theorems, {3} with standard axioms only, {4} errors, {5} sorry warnings, {6} s" -f `
  $(if ($ok) { 'ALL CLEAN' } else { 'FAILED' }), @($files).Count, $names.Count,
  ($axiomLines.Count - $bad.Count), $errors.Count, $sorryBuild.Count, [int]$sw.Elapsed.TotalSeconds)
if ($ok) { exit 0 } else { exit 1 }
