import json
import time
import random

print("Starting Network Simulator... Press Ctrl+C to stop.")

while True:
    try:
        # 1. Read the current network state
        with open("mock_data/topology_data.json", "r") as file:
            data = json.load(file)
        
        # 2. Pick a random device from ALL nodes (Leaves and Spines)
        target_device = random.choice(data["nodes"])
        
        # 3. Toggle its status
        target_device["status"] = "down" if target_device["status"] == "up" else "up"
        print(f"[ALERT] {target_device['id']} state changed to: {target_device['status'].upper()}")

        # 4. Write the new state back to the file
        with open("mock_data/topology_data.json", "w") as file:
            json.dump(data, file, indent=4)
        
        # Wait 5 seconds before changing another one
        time.sleep(5)
        
    except Exception as e:
        print(f"Error simulating network: {e}")
        time.sleep(5)