import subprocess
import csv
import json

designs = ["counter", "adder", "mux"]
results = []


def synthesize(name, design_file):
    subprocess.run([
        "yosys", "-q", "-p",
        f"read_verilog {design_file}; synth -top {name}; "
        f"tee -q -o stats.json stat -json"
    ])

    with open("stats.json") as f:
        stats = json.load(f)

    design = stats["design"]
    cells = int(design["num_cells"])

    flip_flops = 0
    for cell_type, count in design["num_cells_by_type"].items():
        if "DFF" in cell_type:
            flip_flops += int(count)

    return cells, flip_flops


for name in designs:
    design_file = f"chip_designs/{name}.v"
    test_file = f"tests/{name}_tb.v"

    subprocess.run(["iverilog", "-o", "sim.out", design_file, test_file])
    output = subprocess.run(["vvp", "sim.out"], capture_output=True, text=True)

    if "PASS" in output.stdout:
        status = "PASS"
        cells, flip_flops = synthesize(name, design_file)
    else:
        status = "FAIL"
        cells, flip_flops = "", ""

    print(f"{name}: {status}, cells: {cells}, flip-flops: {flip_flops}")
    results.append([name, status, cells, flip_flops])

with open("results.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["design", "status", "cells", "flip_flops"])
    writer.writerows(results)

print("Saved results to results.csv")