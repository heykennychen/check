#!/bin/zsh
# The exact benchmark batches. Caps add up to 59 five-hour points and 12 weekly points.
set -e
cd "${0:A:h}"
# 1. Sol: reading and coding tasks
python3 run_bench.py --config T2:gpt-6.2-sol:medium --config T1:gpt-6.2-sol:medium --reps 30 --block 5 --max-5h 22 --max-weekly 4
# 2. GPT-6.3 Astra against GPT-6.2 Astra: coding task
python3 run_bench.py --config T2:gpt-6.3-astra:medium --config T2:gpt-6.2-astra:medium --reps 30 --block 5 --max-5h 26 --max-weekly 5
# 3. The same two models: no-tools task
python3 run_bench.py --config T0:gpt-6.3-astra:medium --config T0:gpt-6.2-astra:medium --reps 40 --block 10 --max-5h 11 --max-weekly 3
