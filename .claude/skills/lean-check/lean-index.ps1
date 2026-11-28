# Build docs/assets/lean-index.json: for every Lean name a proof page cites in <code>, the file and
# line range of its declaration in the project's Lean sources, its docstring, and its statement,
# copied verbatim. proof.js reads it to show the statement in a popup and link to the lines.
#
#   lean-index.ps1          check that the committed index is current (exit 1 if not)
#   lean-index.ps1 -Write   regenerate it; do this whenever a Lean file or a page's citations change
#
# A cited name resolves to the project declaration whose full name equals it or ends in "." + it.
# A name that matches two declarations is reported as ambiguous: qualify it on the page.
# An unresolved name with an underscore is listed as a Mathlib name (check-pages.ps1 checks that it
# exists). Any other unresolved <code> text is not a Lean name and is left out.
# -DocsDir uses pages in another folder (for testing); the default is the repo's docs/.
param([switch]$Write, [string]$DocsDir)
$ErrorActionPreference = 'Stop'
$root = Split-Path (Split-Path (Split-Path $PSScriptRoot -Parent) -Parent) -Parent
if (-not $DocsDir) { $DocsDir = Join-Path $root 'docs' }
$docsFull = (Resolve-Path $DocsDir).Path.TrimEnd('\', '/')
$out = Join-Path $docsFull 'assets/lean-index.json'
$srcDirs = @('halfline_lt/HalflineLt', 'halfline_lt/Proofs')
$repoBlob = 'https://github.com/ndesmo/leaning/blob/main/'

$declRe = '^(?:(?:private|protected|noncomputable|nonrec|partial|unsafe)\s+)*(theorem|lemma|def|abbrev|instance|structure|inductive)\s+([^\s(:{\[]+)'
# Lines at column 0 that still belong to the declaration above them.
$contRe = '^(termination_by|decreasing_by|where|deriving|\|)'

# The statement: the declaration text up to the first ":=" outside brackets (or a "|" line, or
# "where"), without that ":=" and anything after it on the line.
$open = '([{' + [char]0x27E8   # and the angle bracket used for anonymous constructors
$close = ')]}' + [char]0x27E9
function Get-Statement([string[]]$lines, [int]$i, [int]$last) {
  $depth = 0
  $acc = @()
  for ($j = $i; $j -le $last; $j++) {
    $line = $lines[$j]
    if ($j -gt $i -and $depth -eq 0 -and $line -match '^\s*(\||where\b)') { break }
    $cut = -1
    for ($c = 0; $c -lt $line.Length; $c++) {
      $ch = $line[$c]
      if ($ch -eq '-' -and $c + 1 -lt $line.Length -and $line[$c + 1] -eq '-') { break }
      if ($open.IndexOf($ch) -ge 0) { $depth++ }
      elseif ($close.IndexOf($ch) -ge 0) { $depth-- }
      elseif ($depth -eq 0 -and $ch -eq ':' -and $c + 1 -lt $line.Length -and $line[$c + 1] -eq '=') { $cut = $c; break }
    }
    if ($cut -ge 0) { $acc += $line.Substring(0, $cut).TrimEnd(); break }
    $acc += $line
  }
  return ($acc -join "`n").TrimEnd()
}

$decls = @()
foreach ($d in $srcDirs) {
  $dir = Join-Path $root $d
  if (-not (Test-Path $dir)) { continue }
  foreach ($f in Get-ChildItem $dir -Recurse -Filter *.lean | Sort-Object FullName) {
    $rel = ($f.FullName.Substring($root.Length + 1)) -replace '\\', '/'
    $lines = [IO.File]::ReadAllText($f.FullName) -split "\r?\n"
    $ns = New-Object System.Collections.ArrayList
    $docStart = -1; $attrStart = -1
    $pending = $null
    for ($i = 0; $i -lt $lines.Count; $i++) {
      $line = $lines[$i]
      # A column-0 line that is not a continuation ends the previous declaration.
      if ($pending -and $line -match '^\S' -and $line -notmatch $contRe) {
        $e = $i - 1
        while ($e -gt $pending.Decl -and $lines[$e].Trim() -eq '') { $e-- }
        $pending.End = $e; $decls += $pending; $pending = $null
      }
      if ($line -match '^namespace\s+(\S+)') { [void]$ns.Add($Matches[1]); continue }
      if ($line -match '^section\b') { [void]$ns.Add(''); continue }
      if ($line -match '^end\b') { if ($ns.Count) { $ns.RemoveAt($ns.Count - 1) }; continue }
      if ($line -match '^/-(?!-)') {   # a top-level block comment (e.g. the module doc): skip it
        while ($i -lt $lines.Count -and $lines[$i] -notmatch '-/\s*$') { $i++ }
        $docStart = -1; $attrStart = -1
        continue
      }
      if ($line -match '^/--') {
        $docStart = $i
        while ($i -lt $lines.Count -and $lines[$i] -notmatch '-/\s*$') { $i++ }
        continue
      }
      if ($line -match '^@\[') { if ($attrStart -lt 0) { $attrStart = $i }; if ($line -match '\]\s*$') { continue } }
      $body = $line -replace '^@\[[^\]]*\]\s*', ''
      if ($line -match '^\S' -and $body -match $declRe) {
        $name = $Matches[2]
        $prefix = (@($ns | Where-Object { $_ }) -join '.')
        $full = if ($name -like '_root_.*') { $name.Substring(6) } elseif ($prefix) { "$prefix.$name" } else { $name }
        $start = $i
        if ($attrStart -ge 0) { $start = $attrStart }
        $doc = ''
        if ($docStart -ge 0) {
          $start = $docStart
          $doc = (($lines[$docStart..($i - 1)] -join "`n") -replace '(?s)^/--\s*', '' -replace '(?s)\s*-/\s*(@\[.*)?$', '').Trim()
          $doc = ($doc -split "\n" | ForEach-Object { $_.Trim() }) -join ' '
        }
        $pending = [pscustomobject]@{ Full = $full; File = $rel; Start = $start; Decl = $i; End = $i; Kind = $Matches[1]; Doc = $doc; Lines = $lines }
      }
      if ($line -match '^\S' -and $line -notmatch '^@\[') { $docStart = -1; $attrStart = -1 }
    }
    if ($pending) {
      $e = $lines.Count - 1
      while ($e -gt $pending.Decl -and $lines[$e].Trim() -eq '') { $e-- }
      $pending.End = $e; $decls += $pending
    }
  }
}

# Every <code> on a page that looks like a Lean name.
$cited = @{}
foreach ($page in Get-ChildItem $docsFull -Recurse -Filter *.html) {
  $rel = $page.FullName.Substring($docsFull.Length + 1) -replace '\\', '/'
  if ($rel -like 'assets/*') { continue }
  $html = [IO.File]::ReadAllText($page.FullName)
  foreach ($m in [regex]::Matches($html, "<code>([\p{L}_][\p{L}\p{N}_'.]*)</code>")) { $cited[$m.Groups[1].Value] = $true }
}

function ConvertTo-JsonString([string]$s) {
  $sb = New-Object Text.StringBuilder
  [void]$sb.Append('"')
  foreach ($ch in $s.ToCharArray()) {
    switch ($ch) {
      '"' { [void]$sb.Append('\"') }
      '\' { [void]$sb.Append('\\') }
      "`n" { [void]$sb.Append('\n') }
      "`t" { [void]$sb.Append('\t') }
      default { if ([int]$ch -lt 32) { [void]$sb.Append(('\u{0:x4}' -f [int]$ch)) } else { [void]$sb.Append($ch) } }
    }
  }
  [void]$sb.Append('"')
  return $sb.ToString()
}

$problems = @()
$entries = @()
# Ordinal order, so the file is the same on Windows and in CI (Linux).
$keys = [string[]]@($cited.Keys)
[Array]::Sort($keys, [StringComparer]::Ordinal)
foreach ($c in $keys) {
  $hits = @($decls | Where-Object { $_.Full -ceq $c -or $_.Full.EndsWith(".$c", [StringComparison]::Ordinal) })
  if ($hits.Count -gt 1) { $problems += "${c}: ambiguous, matches $(($hits | ForEach-Object Full) -join ', '); qualify it on the page"; continue }
  if ($hits.Count -eq 1) {
    $h = $hits[0]
    $last = $h.End
    if ($h.Kind -in 'def', 'abbrev', 'structure', 'inductive' -and ($h.End - $h.Decl) -lt 15) { $stmt = ($h.Lines[$h.Decl..$h.End] -join "`n").TrimEnd() }
    else { $stmt = Get-Statement $h.Lines $h.Decl $last }
    $entries += '  ' + (ConvertTo-JsonString $c) + ': {"n": ' + (ConvertTo-JsonString $h.Full) + ', "k": ' + (ConvertTo-JsonString $h.Kind) +
      ', "f": ' + (ConvertTo-JsonString $h.File) + ', "a": ' + ($h.Start + 1) + ', "b": ' + ($h.End + 1) +
      ', "d": ' + (ConvertTo-JsonString $h.Doc) + ', "s": ' + (ConvertTo-JsonString $stmt) + '}'
  } elseif ($c -match '_' -and $c -match '\p{L}') {
    $entries += '  ' + (ConvertTo-JsonString $c) + ': {"m": 1}'
  }
}

$json = "{`n" + '"repo": ' + (ConvertTo-JsonString $repoBlob) + ",`n" + '"names": {' + "`n" + ($entries -join ",`n") + "`n}}`n"
$problems | ForEach-Object { Write-Output "LEANINDEX $_" }
if ($Write) {
  [IO.File]::WriteAllText($out, $json, (New-Object Text.UTF8Encoding $false))
  Write-Output "wrote $out ($($entries.Count) names)"
  if ($problems.Count) { exit 1 } else { exit 0 }
}
$current = if (Test-Path $out) { [IO.File]::ReadAllText($out) -replace "\r\n", "`n" } else { '' }
if ($current -cne $json) {
  Write-Output "LEANINDEX docs/assets/lean-index.json is out of date; run .claude/skills/lean-check/lean-index.ps1 -Write"
  exit 1
}
if ($problems.Count) { exit 1 } else { exit 0 }
