from pathlib import Path

import pandas as pd


def growth_percent(series):
    previous = series.shift()
    return (series - previous).div(previous.where(previous != 0)) * 100


def load_financial_data(file_path=Path(__file__).with_name("data.csv")):
    data = pd.read_csv(file_path)

    required_columns = ["Year", "Revenue", "Net_Income", "Debt"]

    for column in required_columns:
        if column not in data.columns:
            raise ValueError(f"Missing column: {column}")

        data[column] = pd.to_numeric(data[column], errors="coerce")

    data = data.dropna(subset=required_columns)
    data = data.sort_values("Year").reset_index(drop=True)

    if data.empty:
        raise ValueError("The CSV file contains no valid data.")

    data["Revenue_Growth"] = growth_percent(data["Revenue"])

    data["Profit_Margin"] = (
        data["Net_Income"] / data["Revenue"].where(data["Revenue"] != 0)
    ) * 100

    data["Debt_Growth"] = growth_percent(data["Debt"])

    return data
