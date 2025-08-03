from typing_extensions import Optional
from fastapi import FastAPI, Request
import requests
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# Enable CORS for all origins
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Response schema
@app.get("/get-location/")
def get_location(request: Request, ip: Optional[str] = None):
    # If no IP provided, get it from client request
    if not ip:
        if request.client and request.client.host:
            ip = request.client.host
        else:
            return {"error": "IP address could not be determined from request."}

    try:
        response = requests.get(f"https://ipinfo.io/{ip}/json")
        data = response.json()

        location_info = {
            "IP": data.get("ip"),
            "City": data.get("city"),
            "Region": data.get("region"),
            "Country": data.get("country"),
            "Location (lat,long)": data.get("loc"),
            "Organization": data.get("org")
        }
        return location_info

    except Exception as e:
        return {"error": str(e)}
