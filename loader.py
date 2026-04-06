import yaml
from pathlib import Path
from typing import TypedDict

class StopConfig(TypedDict):
    trains: dict[str, str]
    buses: dict[str, str]

def load_stoppoints(path: str = "stoppoints.yaml") -> StopConfig:
    with open(Path(path), "r", encoding="utf-8") as f:
        data = yaml.safe_load(f)

    return data

def load_tube_colours(path: str = "tube_colours.yaml") -> StopConfig:
    with open(Path(path), "r", encoding="utf-8") as f:
        data = yaml.safe_load(f)

    return data
