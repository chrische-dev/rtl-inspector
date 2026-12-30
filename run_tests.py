import subprocess
import csv

designs = ["counter", "adder", "mux"]
results = []

for name in designs:
    design_file = f"chip_designs/{name}.v"
    test_file = f"tests/{name}_tb.v"

    subprocess.run(["iverilog", "-o", "sim.out", design_file, test_file])
    output = subprocess.run(["vvp", "sim.out"], capture_output=True, text=True)

    if "PASS" in output.stdout:
        status = "PASS"
    else:
        status = "FAIL"

    print(f"{name}: {status}")
    results.append([name, status])

with open("results.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["design", "status"])
    writer.writerows(results)

print("Saved results to results.csv")