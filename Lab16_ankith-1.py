"""
Program Name: Ohio Unemployment Plot
Author: Ankith Srivathsan
Purpose: Read Ohio unemployment data from OHUR.csv and plot it as a
    time-series line graph using matplotlib, then save it as an image.
Starter Code: None. Data from FRED Economic Data (https://fred.stlouisfed.org/).
Date: 12/13/2026
"""

import csv
from datetime import datetime

import matplotlib.pyplot as plt


def read_data(filename: str) -> tuple[list[datetime], list[float]]:
    """Read dates and unemployment rates from a CSV file.

    Args:
        filename: Path to the CSV file.

    Returns:
        A tuple of (dates, rates) lists.
    """
    dates = []
    rates = []

    with open(filename) as file:
        reader = csv.reader(file)
        header_row = next(reader)

        for index, column_header in enumerate(header_row):
            print(index, column_header)

        for row in reader:
            try:
                current_date = datetime.strptime(row[0], "%Y-%m-%d")
                rate = float(row[1])
            except ValueError:
                print(f"Skipping bad row: {row}")
            else:
                dates.append(current_date)
                rates.append(rate)

    return dates, rates


def plot_data(dates: list[datetime], rates: list[float], output_file: str) -> None:
    """Plot unemployment rates over time and save the figure.

    Args:
        dates: List of datetime objects for the x-axis.
        rates: List of unemployment rates for the y-axis.
        output_file: File name for the saved image.
    """
    fig, ax = plt.subplots()
    ax.plot(dates, rates, color="red")
    ax.set_title("Ohio Unemployment (by Month): 1976 - 2022", fontsize=16)
    ax.set_xlabel("Date", fontsize=14)
    ax.set_ylabel("Unemp Rate", fontsize=14)
    fig.autofmt_xdate()

    plt.savefig(output_file)
    plt.show()


def main() -> None:
    """Read the Ohio unemployment data and create the plot."""
    dates, rates = read_data("OHUR.csv")
    plot_data(dates, rates, "ohio_unemployment.png")


if __name__ == "__main__":
    main()