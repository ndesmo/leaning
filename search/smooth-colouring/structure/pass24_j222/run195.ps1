# Start (or resume) the n = 195 (J_{2,2,2}) j3dfs run as a detached process; prints the PID.
# Usage (PowerShell, from this directory): .\run195.ps1 [-Threads 4] [-TLimit 60] [-Tag run1]
param([int]$Threads = 4, [double]$TLimit = 60, [string]$Tag = "run1")
$here = Split-Path -Parent $MyInvocation.MyCommand.Path
$d = "out\n195_222"
New-Item -ItemType Directory -Force (Join-Path $here $d) | Out-Null
$argl = "195 3 2 5 2 13 2 --split 2 --threads $Threads --tlimit $TLimit --ckpt $d\ck.txt --witdir $d"
$p = Start-Process -FilePath (Join-Path $here "j3dfs.exe") -ArgumentList $argl -WorkingDirectory $here -WindowStyle Hidden -PassThru `
     -RedirectStandardOutput (Join-Path $here "logs\n195_222_$Tag.log") -RedirectStandardError (Join-Path $here "logs\n195_222_$Tag.err")
$line = "222 PID $($p.Id) ($Tag) : j3dfs.exe $argl"
$line
$line | Out-File -Append -Encoding ascii (Join-Path $here "logs\pids.txt")
