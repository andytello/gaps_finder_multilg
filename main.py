# File: main.py

from analysis_functions import perform_full_analysis, print_analysis_results

DEFAULT_INPUT_DATA = """
lg7 1   122,lg7 267 415,lg7 413 547,lg7 552 718,lg7 718 897,lg7 896 1055,lg7    1144    1212,lg7    1211    1685, lg3 2 500, lg1 2 500, lg1 505 1000, lg1 400 1002, lg1 2000 3000
"""

SEQUENCE_LENGTH = 6401


def main() -> None:
    """Run a sample analysis with default input data."""
    results = perform_full_analysis(DEFAULT_INPUT_DATA, SEQUENCE_LENGTH)
    print_analysis_results(results)


if __name__ == "__main__":
    main()
