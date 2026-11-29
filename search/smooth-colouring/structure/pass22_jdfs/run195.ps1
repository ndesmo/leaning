# Start (or resume) the four n = 195 jdfs runs as detached processes; prints PIDs.
# Usage (PowerShell, from this directory): .\run195.ps1 [-Threads 1] [-TLimit 60] [-Tag run1]
param([int]$Threads = 1, [double]$TLimit = 60, [string]$Tag = "run1")
$here = Split-Path -Parent $MyInvocation.MyCommand.Path
$runs = @(@("321", "3 3 5 2 13"), @("231", "3 2 5 3 13"), @("212", "3 2 13 2 5"), @("122", "5 2 13 2 3"))
foreach ($r in $runs) {
  $t = $r[0]; $d = "out\n195_$t"
  New-Item -ItemType Directory -Force (Join-Path $here $d) | Out-Null
  $argl = "195 $($r[1]) --split 2 --threads $Threads --tlimit $TLimit --ckpt $d\ck.txt --witdir $d"
  $p = Start-Process -FilePath (Join-Path $here "jdfs.exe") -ArgumentList $argl -WorkingDirectory $here -WindowStyle Hidden -PassThru `
       -RedirectStandardOutput (Join-Path $here "logs\n195_${t}_$Tag.log") -RedirectStandardError (Join-Path $here "logs\n195_${t}_$Tag.err")
  "$t PID $($p.Id) : jdfs.exe $argl"
}
