from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from datetime import datetime
import math

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"]
)

latest_measurement = None


@app.post("/api/temperature/outside")
def add_outside_temperature(data: dict):
    global latest_measurement

    device_id = data.get("deviceId")
    value = data.get("value")

    if not isinstance(device_id, str) or not device_id.strip():
        raise HTTPException(status_code=400, detail="Invalid deviceId")

    if data.get("type") != "temperature" or data.get("location") != "outside":
        raise HTTPException(status_code=400, detail="Only outside temperature is allowed")

    if type(value) not in (int, float):
        raise HTTPException(status_code=400, detail="Invalid value")

    if type(value) == float and not math.isfinite(value):
        raise HTTPException(status_code=400, detail="Value must be finite")

    if data.get("unit") != "°C":
        raise HTTPException(status_code=400, detail="Unit must be °C")

    try:
        timestamp = datetime.fromisoformat(data.get("timestamp"))
    except (ValueError, TypeError):
        raise HTTPException(status_code=400, detail="Invalid timestamp")

    if timestamp.tzinfo is None:
        raise HTTPException(status_code=400, detail="Timezone is required")

    latest_measurement = {
        "deviceId": device_id,
        "type": data["type"],
        "location": data["location"],
        "value": value,
        "unit": data["unit"],
        "timestamp": data["timestamp"]
    }

    return latest_measurement


@app.get("/api/temperature/outside/latest")
def get_outside_temperature():
    if latest_measurement is None:
        raise HTTPException(status_code=404, detail="No measurement available")

    return latest_measurement