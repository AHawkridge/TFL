from fastapi import FastAPI, Request
from fastapi.templating import Jinja2Templates
from datetime import datetime
from loader import load_stoppoints, StopConfig, load_tube_colours
from trains import Trains
import os

TFL_KEY = os.getenv("TFL_KEY")
app = FastAPI()
templates = Jinja2Templates(directory="./templates")


@app.get("/")
def home(request: Request):
    config = load_stoppoints()
    trains_api = Trains(api_key=TFL_KEY)

    all_stations = {}

    for station in config["TRAINS"]:
        arrivals = trains_api.get_trains_from_stoppoint(
            config["TRAINS"][station]
        )
        if arrivals:
            line, colour = trains_api.get_trainline_color(arrivals)
            all_stations[station] = {
                "line": line,
                "colour": colour,
                "trains": display(arrivals)
            }
        else:
            all_stations[station] = None



    return templates.TemplateResponse(
        request = request,
        name = "trains.html",
        context = {
            "time": datetime.now().strftime('%H:%M:%S'),
            "stations": all_stations,
        }
    )


def display(trains: list[dict[str, int]], limit: int = 10) -> list[dict]:
    rows = []
    for t in trains[:limit]:
        mins = t["timeToStation"] // 60
        destination = t.get("destinationName", t.get("towards", ""))
        rows.append({
            "mins": mins,
            "destination": destination,
            "platform": t.get("platformName", "")
        })
    return rows

def format_line_status(data: list[dict]) -> list[dict]:
    colours = load_tube_colours()

    allowed_modes = {
        "tube",
        "overground",
        "dlr",
        "elizabeth-line",
        "tram"
    }

    lines = []

    for line in data:
        if line["modeName"] not in allowed_modes:
            continue

        status = line["lineStatuses"][0]["statusSeverityDescription"]

        lines.append({
            "name": line["name"],
            "status": status,
            "mode": line["modeName"],
            "colour": colours.get(line["name"].lower(), "#ffffff")
        })

    # Optional: sort so problems appear first
    severity_order = {
        "Severe Delays": 0,
        "Part Suspended": 1,
        "Suspended": 2,
        "Minor Delays": 3,
        "Good Service": 4
    }

    lines.sort(key=lambda x: severity_order.get(x["status"], 99))

    return lines
