import requests
from loader import load_tube_colours

class Trains:
    def __init__(self, api_key: str):
        self.tfl_key: str = api_key


    def get_trains_from_stoppoint(self,stoppoint_id: str) -> list[str]:
        """
        Gets incoming and outgoing trains from a station id.

        """
        url: str = f"https://api.tfl.gov.uk/StopPoint/{stoppoint_id}/Arrivals"
        response = requests.get(url, params={"app_key": self.tfl_key})
        response.raise_for_status()

        arrivals:list[str] = response.json()
        arrivals.sort(key=lambda t: t["timeToStation"])
        return arrivals

    def get_trainline_color(self, arrivals) -> dict:
        """
        Gets the trainlaine and the corresponding colour from the station
        """
        try:
            colours = load_tube_colours()
            line = arrivals[0]["lineName"]
            return line, colours[line.lower()]
        except KeyError:
            colours = load_tube_colours()
            return "bus", colours["bus"]

    def get_all_line_status(self) -> list[dict]:
        url = "https://api.tfl.gov.uk/Line/Status"
        response = requests.get(url, params={"app_key": self.tfl_key})
        response.raise_for_status()
        return response.json()
