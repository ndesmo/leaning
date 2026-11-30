# Wait for the first n = 195 sweep (PID given) to exit, then rerun the TIMEOUT tasks with no time
# limit (same checkpoint; finished tasks are skipped).  Usage: .\chain195.ps1 -WaitPid 26164 [-Threads 4]
param([int]$WaitPid, [int]$Threads = 4)
$here = Split-Path -Parent $MyInvocation.MyCommand.Path
try { Wait-Process -Id $WaitPid -ErrorAction Stop } catch {}
& (Join-Path $here "run195.ps1") -Threads $Threads -TLimit 0 -Tag run2
