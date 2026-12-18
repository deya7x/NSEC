# Smart Energy Meter & Electricity Consumption Analyser

A teaching-oriented Streamlit application for B.Tech Electrical Engineering students. Students can configure household/lab appliances, estimate daily and monthly energy use, inspect an estimated hourly load profile, calculate an illustrative electricity bill, and test an LED retrofit scenario.

## Features

- Editable appliance table with quantity, rated power, hours/day and start hour.
- Add custom appliances.
- Daily and monthly energy calculations in kWh.
- Connected load and estimated hourly average-load profile.
- Configurable progressive tariff slabs, fixed charge and duty/tax.
- Appliance-wise energy and bill breakdown charts.
- LED replacement what-if analysis.
- CSV export of appliance calculations and hourly profile.
- Teaching notes, equations and discussion questions.

## Requirements

- Python 3.10 or later recommended.
- Packages listed in `requirements.txt`.
- No API key or internet connection is required after packages are installed.

## Run locally

```bash
python -m venv .venv

# Windows PowerShell
.venv\Scripts\Activate.ps1

# macOS / Linux
source .venv/bin/activate

pip install -r requirements.txt
streamlit run app.py
```

Streamlit will print a local URL, normally `http://localhost:8501`.

## How to use in class

1. Start with the sample appliances.
2. Ask students to identify which appliance consumes the most energy.
3. Change the fan operating hours and observe the daily/monthly kWh change.
4. Change the start hour and observe how the hourly load profile shifts.
5. Add a water pump or another appliance and compare connected load.
6. Open **What-if lab** and compare conventional bulbs with LED bulbs.
7. Change tariff slabs in the sidebar and observe the estimated bill.
8. Export CSV results and compare different scenarios.

## Calculation model

For each appliance:

`Daily energy (kWh) = Quantity × Rated power (W) × Hours/day ÷ 1000`

`Monthly energy (kWh) = Daily energy × Days in billing month`

The hourly profile assumes each appliance runs continuously for its entered hours, beginning at its start hour. It handles schedules that cross midnight. The plotted value for each hour is the average load during that hour, not a sub-second demand trace.

The bill estimate applies progressive energy slabs to monthly kWh, then adds the fixed charge and a user-configured percentage duty/tax to the energy charge. The tariff values are illustrative, not an official local tariff.

## Important limitations

This is an educational estimator, not an actual smart-meter reader or official bill calculator. It does not model appliance duty cycles, motor starting current, power factor, reactive energy, demand charges, time-of-use tariffs, voltage variation or utility-specific taxes. Refrigerator compressor operation, for example, is represented by a simplified equivalent number of running hours.
