from flask import Flask,render_template
from datetime import datetime
from trains import Trains
from loader import load_stoppoints, StopConfig

app = Flask(__name__)

@app.route("/")
def home():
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

    return render_template(
        "trains.html",
        time=datetime.now().strftime('%H:%M:%S'),
        stations=all_stations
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
    print(datetime.now().strftime('%H:%M:%S'))
    config: StopConfig = load_stoppoints()
    trains: Trains = Trains(api_key = TFL_KEY)
    kilburnhr:list[str]= trains.get_trains_from_stoppoint(config["TRAINS"]["KILBURN_PARK"])
    kilburn = trains.get_trains_from_stoppoint(config["TRAINS"]["KILBURN"])
    for i in (config["TRAINS"]):
        arrivals = trains.get_trains_from_stoppoint(config["TRAINS"][i])
        if arrivals:
            display(trains= arrivals)
        else:
            print(f"\nNo trains departing from: {i}")
