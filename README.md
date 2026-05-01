# Dynamic Network Topology Visualizer

A full-stack network monitoring dashboard that provides real-time visualization of L2/L3 network topologies. Built to replace static spreadsheet tracking by parsing routing/switching states and rendering them in an interactive web interface.

## 🚀 Tech Stack
* **Backend:** Python, FastAPI
* **Frontend:** HTML/JS, Vis.js
* **Data Processing:** JSON parsing (simulating pyATS/Genie parsed state data)
* **Automation:** Automated state-polling and real-time frontend rendering

## 💡 How It Works
1. **State Simulation:** A Python daemon (`network_simulator.py`) mimics live network changes (e.g., OSPF link down/up) by updating a central state file.
2. **REST API:** A FastAPI server (`main.py`) exposes the current network topology and state via a `/api/topology` endpoint.
3. **Interactive Dashboard:** The frontend (`index.html`) polls the API every 3 seconds, dynamically updating link colors and node statuses without requiring a page refresh.

## ⚙️ Quick Start
1. Clone the repository.
2. Install dependencies: `pip3 install -r requirements.txt`
3. Start the API server: `uvicorn main:app --reload`
4. Start the network simulator: `python3 network_simulator.py`
5. Open `index.html` in your browser.