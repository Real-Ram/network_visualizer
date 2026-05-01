from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import json

# Initialize the FastAPI application
app = FastAPI(title="Network Topology API")

# Allow our future frontend to talk to this API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], 
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {"message": "Network Visualizer API is running!"}

@app.get("/api/topology")
def get_topology():
    """Reads the mock network data and returns it as JSON."""
    try:
        with open("mock_data/topology_data.json", "r") as file:
            data = json.load(file)
            return data
    except FileNotFoundError:
        return {"error": "Topology data file not found."}

# To run this server, type this in your terminal:
# uvicorn main:app --reload
