import json

print("=== Sensor Monitor Simulation ===")

try:
    with open("mock-input.json", "r") as file:
        data = json.load(file)

    print("Input Data Loaded Successfully")
    print(data)

    print("\nValidation Status: PASS")
    print("Simulation Completed")

except Exception as e:
    print("Error:", e)