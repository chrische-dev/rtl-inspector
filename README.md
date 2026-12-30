# RTL Inspector

A Python tool that tests Verilog chip designs with simulation, then runs synthesis on the passing designs and saves the results to a CSV.

## How it works
1. **Simulation:** each design is tested with its testbench using Icarus Verilog
2. **Synthesis:** designs that pass are turned into logic gates using Yosys
3. **Report:** results are saved to `results.csv`

## Designs
| Design | What it does |
|---|---|
| counter | 4-bit counter that counts up each clock tick and resets to 0 |
| adder | Adds two 4-bit numbers |
| mux | Picks one of two 4-bit inputs based on a select signal |

## Sample results
| design | status | cells | flip_flops |
|---|---|---|---|
| counter | PASS | 10 | 4 |
| adder | PASS | 17 | 0 |
| mux | PASS | 4 | 0 |

## Setup (macOS)
```
brew install icarus-verilog yosys
```

## Run
```
python3 run_tests.py
```

## Next steps
- Add more designs
- Take passing designs through place and route to a GDS layout