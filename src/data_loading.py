"""
Downloads NASA's jet engine run-to-failure data (often called C-MAPSS, after the simulator it came
from) and loads it into tables.

Each row is one flight (a "cycle") of one engine: the engine number, the cycle number, three
operating settings and 21 sensor readings. In the training files every engine runs until it fails.
In the test files each engine stops some time before failing, and a separate file gives how many
cycles it really had left.

There are four sets: FD001 to FD004. FD001 is the simplest (one flight condition, one kind of
fault), so most of this project starts there.

Run it with:
    python3 src/data_loading.py
"""

import io
import zipfile
from pathlib import Path

import pandas as pd
import requests

ROOT = Path(__file__).resolve().parent.parent
RAW_DIR = ROOT / "data" / "raw"
URL = "https://data.nasa.gov/docs/legacy/CMAPSSData.zip"
SETS = ["FD001", "FD002", "FD003", "FD004"]
SENSORS = [f"s{i}" for i in range(1, 22)]
COLUMNS = ["unit", "cycle", "setting1", "setting2", "setting3"] + SENSORS


def download(force=False):
    """Downloads and unzips the data into data/raw/ unless it's already there."""
    if (RAW_DIR / "train_FD001.txt").exists() and not force:
        return RAW_DIR
    print(f"Downloading {URL} (about 12MB) ...")
    response = requests.get(URL, timeout=120)
    response.raise_for_status()
    RAW_DIR.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(io.BytesIO(response.content)) as z:
        for name in z.namelist():
            if name.endswith(".txt"):
                (RAW_DIR / Path(name).name).write_bytes(z.read(name))
    return RAW_DIR


def read_table(text_or_path):
    """Reads one of the space-separated data files into a table with named columns."""
    if isinstance(text_or_path, str) and "\n" in text_or_path:
        text_or_path = io.StringIO(text_or_path)
    table = pd.read_csv(text_or_path, sep=r"\s+", header=None)
    table = table.iloc[:, :len(COLUMNS)]
    table.columns = COLUMNS
    table[["unit", "cycle"]] = table[["unit", "cycle"]].astype(int)
    return table


def load(dataset="FD001", split="train"):
    """The train or test table for one of FD001 to FD004."""
    download()
    return read_table(RAW_DIR / f"{split}_{dataset}.txt")


def load_true_rul(dataset="FD001"):
    """How many cycles each test engine really had left after its last row, in engine order."""
    download()
    return pd.read_csv(RAW_DIR / f"RUL_{dataset}.txt", header=None).iloc[:, 0].to_numpy()


if __name__ == "__main__":
    parts = []
    for name in SETS:
        train, test = load(name, "train"), load(name, "test")
        rul = load_true_rul(name)
        print(f"{name}: {train['unit'].nunique()} training engines ({len(train)} rows), "
              f"{test['unit'].nunique()} test engines ({len(test)} rows), {len(rul)} true remaining lives")
        parts.append(f"{name}={train['unit'].nunique()},{len(train)},{test['unit'].nunique()},{len(test)}")
    print("SUMMARY " + " ".join(parts))
