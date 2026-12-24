# Energy Recovery Monitor

A beginner-friendly Python + Streamlit dashboard that explores how much energy an industrial machine could recover and how much it actually recovers.

## Features

- Loads the included sample machine-energy dataset.
- Calculates recovered-energy rate and recovery efficiency.
- Shows total consumption, recovered energy, and estimated energy not yet recovered.
- Visualizes daily energy consumption and recovery.
- Gives a simple rule-based recommendation for machines with low recovery efficiency.
- Includes a small automated test suite.

> **Important:** The included CSV is illustrative sample data, not live sensor data. The dashboard is an educational prototype and does not control industrial equipment.

## Run locally

1. Install Python 3.9 or later.
2. Clone this repository:
   ```bash
   git clone https://github.com/Rohith9894/myproject.git
   cd myproject
   ```
3. Create and activate a virtual environment (recommended).
4. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
5. Start the dashboard:
   ```bash
   streamlit run app.py
   ```

## Dataset format

The CSV uses these columns:

| Column | Meaning |
| --- | --- |
| date | Date of the observation |
| machine | Machine identifier |
| energy_consumed_kwh | Energy consumed in kWh |
| recoverable_energy_kwh | Estimated energy available for recovery in kWh |
| recovered_energy_kwh | Energy actually recovered in kWh |

Replace `data/sample_energy.csv` with properly measured data using the same column names to explore a real use case.

## Run tests

```bash
python -m unittest discover -s tests -v
```

## Future improvements

- Connect current, voltage, temperature, or vibration sensors.
- Store live readings in a database.
- Train a model to predict recoverable energy.
- Add machine-specific alerts and downloadable reports.

## License

This project is released under the MIT License. See [LICENSE](LICENSE).
