"""Utility functions for the Energy Recovery Monitor dashboard."""

from pathlib import Path

import pandas as pd

REQUIRED_COLUMNS = {
    "date",
    "machine",
    "energy_consumed_kwh",
    "recoverable_energy_kwh",
    "recovered_energy_kwh",
}


def load_energy_data(path: str | Path) -> pd.DataFrame:
    """Load and validate an energy CSV file."""
    data = pd.read_csv(path)
    missing = REQUIRED_COLUMNS.difference(data.columns)
    if missing:
        raise ValueError(f"Missing required columns: {', '.join(sorted(missing))}")

    for column in (
        "energy_consumed_kwh",
        "recoverable_energy_kwh",
        "recovered_energy_kwh",
    ):
        data[column] = pd.to_numeric(data[column], errors="coerce")

    if data[list(REQUIRED_COLUMNS - {"date", "machine"})].isna().any().any():
        raise ValueError("Energy columns must contain valid numeric values.")

    if (data[list(REQUIRED_COLUMNS - {"date", "machine"})] < 0).any().any():
        raise ValueError("Energy values cannot be negative.")

    data["date"] = pd.to_datetime(data["date"], errors="coerce")
    if data["date"].isna().any():
        raise ValueError("Date column contains invalid dates.")

    if data["machine"].isna().any():
        raise ValueError("Machine names cannot be empty.")

    return data.sort_values("date").reset_index(drop=True)


def calculate_summary(data: pd.DataFrame) -> dict[str, float]:
    """Calculate total energy and recovery efficiency for a dataset."""
    consumed = float(data["energy_consumed_kwh"].sum())
    recoverable = float(data["recoverable_energy_kwh"].sum())
    recovered = float(data["recovered_energy_kwh"].sum())

    efficiency = (recovered / recoverable * 100) if recoverable > 0 else 0.0
    unrecovered = max(recoverable - recovered, 0.0)

    return {
        "consumed": consumed,
        "recoverable": recoverable,
        "recovered": recovered,
        "unrecovered": unrecovered,
        "efficiency": efficiency,
    }


def make_recommendations(data: pd.DataFrame) -> list[str]:
    """Create simple rule-based recommendations from the selected records."""
    summary = calculate_summary(data)
    if summary["recoverable"] == 0:
        return [
            "No recoverable energy is recorded. Check whether suitable "
            "energy sources and measurement sensors have been identified."
        ]

    recommendations = []
    if summary["efficiency"] < 50:
        recommendations.append(
            "Recovery efficiency is below 50%. Inspect the recovery system, "
            "conversion losses, and sensor readings."
        )
    else:
        recommendations.append(
            "Recovery efficiency is at least 50% in this dataset. Continue "
            "monitoring performance and verify readings periodically."
        )

    if summary["unrecovered"] > 0:
        recommendations.append(
            f'{summary["unrecovered"]:.1f} kWh of estimated recoverable energy '
            "was not recovered in the selected records. Investigate whether "
            "some of this energy can be captured safely and economically."
        )

    return recommendations
