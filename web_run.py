from fastapi import FastAPI, Request
from fastapi.templating import Jinja2Templates
from datetime import datetime
from loader import load_stoppoints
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
            all_stations[station] = display(arrivals)
        else:
            all_stations[station] = None

    return templates.TemplateResponse(
        request = request,
        name = "trains.html",
        context = {
            "time": datetime.now().strftime('%H:%M:%S'),
            "stations": all_stations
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


if __name__ == "__main__":
    print(type(templates))
    print(type("trains.html"))
    print(datetime.now().strftime('%H:%M:%S'))
    config: StopConfig = load_stoppoints()
    trains: Trains = Trains(api_key=TFL_KEY)

    kilburnhr: list[str] = trains.get_trains_from_stoppoint(
        config["TRAINS"]["KILBURN_PARK"]
    )
    kilburn = trains.get_trains_from_stoppoint(
        config["TRAINS"]["KILBURN"]
    )

    for i in config["TRAINS"]:
        arrivals = trains.get_trains_from_stoppoint(config["TRAINS"][i])
        if arrivals:
            display(trains=arrivals)
        else:
            print(f"\nNo trains departing from: {i}")

