from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st

from energy_utils import calculate_summary, load_energy_data, make_recommendations

DATA_PATH = Path(__file__).parent / "data" / "sample_energy.csv"

st.set_page_config(
    page_title="Energy Recovery Monitor",
    page_icon="⚡",
    layout="wide",
)

st.title("⚡ Energy Recovery Monitor")
st.caption(
    "An educational dashboard for understanding industrial energy use "
    "and potential energy recovery."
)

try:
    data = load_energy_data(DATA_PATH)
except (FileNotFoundError, ValueError) as error:
    st.error(f"Could not load the sample dataset: {error}")
    st.stop()

st.sidebar.header("Dashboard filters")
machines = ["All machines"] + sorted(data["machine"].unique().tolist())
selected_machine = st.sidebar.selectbox("Machine", machines)

filtered = data.copy()
if selected_machine != "All machines":
    filtered = filtered[filtered["machine"] == selected_machine]

if filtered.empty:
    st.warning("No records found for this selection.")
    st.stop()

summary = calculate_summary(filtered)

first, second, third, fourth = st.columns(4)
first.metric("Energy consumed", f'{summary["consumed"]:.1f} kWh')
second.metric("Recoverable energy", f'{summary["recoverable"]:.1f} kWh')
third.metric("Energy recovered", f'{summary["recovered"]:.1f} kWh')
fourth.metric("Recovery efficiency", f'{summary["efficiency"]:.1f}%')

st.divider()

left, right = st.columns(2)
with left:
    st.subheader("Daily energy overview")
    daily = (
        filtered.groupby("date", as_index=False)[
            ["energy_consumed_kwh", "recovered_energy_kwh"]
        ]
        .sum()
        .sort_values("date")
        .melt(id_vars="date", var_name="energy_type", value_name="energy_kwh")
    )
    daily["energy_type"] = daily["energy_type"].map(
        {
            "energy_consumed_kwh": "Consumed",
            "recovered_energy_kwh": "Recovered",
        }
    )
    figure = px.line(
        daily,
        x="date",
        y="energy_kwh",
        color="energy_type",
        markers=True,
        labels={
            "date": "Date",
            "energy_kwh": "Energy (kWh)",
            "energy_type": "Energy type",
        },
    )
    st.plotly_chart(figure, use_container_width=True)

with right:
    st.subheader("Recoverable vs recovered energy")
    comparison = pd.DataFrame(
        {
            "Category": ["Recoverable", "Recovered"],
            "Energy (kWh)": [
                summary["recoverable"],
                summary["recovered"],
            ],
        }
    )
    bar = px.bar(
        comparison,
        x="Category",
        y="Energy (kWh)",
        color="Category",
        text_auto=".1f",
    )
    st.plotly_chart(bar, use_container_width=True)

st.subheader("Recommendations")
recommendations = make_recommendations(filtered)
for recommendation in recommendations:
    st.info(recommendation)

with st.expander("View sample data"):
    st.dataframe(filtered, use_container_width=True, hide_index=True)

st.caption(
    "Prototype only: sample values are illustrative. Validate measurements "
    "and engineering safety before applying recommendations to real machinery."
)
