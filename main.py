from datetime import datetime
from trains import Trains
from loader import load_stoppoints, StopConfig
import os

TFL_KEY = os.getenv("TFL_KEY")

def display(trains: list[dict[str,int]], limit:int=10)-> None:
    print(f"\n{trains[0]["stationName"]} departures \n")
    for t in trains[:limit]:
        mins: int = t["timeToStation"] // 60
        if 'destinationName' in t:
            print(f"In {mins:2} min | {t['destinationName']:25} \t| {t['platformName']}")
        else:
            print(f"In {mins:2} min | {t['towards']:25} \t\t| {t['platformName']}")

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
