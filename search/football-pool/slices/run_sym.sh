#!/bin/sh
# queue of CP-SAT runs for task 2 (two lanes)
cd "$(dirname "$0")"
( python sym.py cp T0 30 4 eq24; python sym.py cp T1 30 4 eq24; python sym.py cp P0 240 6 eq24; python sym.py cp T3 240 6 eq24; python sym.py cp P1 240 6 eq24; python sym.py cp P0 120 6 min ) > bulk/lane1.log 2>&1 &
( python sym.py cp T4 240 6 eq24; python sym.py cp T5 240 6 eq24; python sym.py cp T2 240 6 eq24; python sym.py cp P2 240 6 eq24 ) > bulk/lane2.log 2>&1 &
wait
