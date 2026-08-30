import argparse
from pathlib import Path
from pipeline import main

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--stack", type=Path, default=Path(r"C:\Users\precimeasure\Downloads\India_May2020_Daily_TimeSeries_Stack.tif"))
    main(parser.parse_args().stack)
