import requests
from typing import Any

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


