# DC Circuit Simulator — Streamlit App

An interactive learning tool for B.Tech Electrical Engineering students. It models ideal DC sources and fixed ohmic resistors in series and parallel arrangements.

## Features

- Select series or parallel circuit topology.
- Change DC supply voltage and use 1–5 resistors with editable resistance values.
- View a schematic that updates with the selected circuit.
- Simulate an open-circuit fault in any resistor/branch.
- Calculate equivalent resistance, source current, branch current, voltage drops and power.
- Check Kirchhoff's Voltage Law (KVL) for series circuits and Kirchhoff's Current Law (KCL) for parallel circuits.
- Explore an Ohm's law voltage sweep and compare series vs parallel arrangements.
- Includes a formula sheet and a short knowledge check.

## Requirements

- Python 3.10 or later
- Internet access is not required to run the application once dependencies are installed.

## Install and run

### Windows (PowerShell or Command Prompt)

```bash
python -m venv .venv
.venv\Scripts\activate
python -m pip install -r requirements.txt
streamlit run app.py
```

### macOS / Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
streamlit run app.py
```

Streamlit will print a local URL, normally `http://localhost:8501`.

## Run calculation tests

```bash
python -m unittest discover -s tests -v
```

## Core electrical model

For series resistors:

- `Req = R1 + R2 + ... + Rn`
- The same current flows through each resistor: `I = Vs / Req`
- Voltage drop: `Vi = I * Ri`

For parallel resistors:

- `1 / Req = 1/R1 + 1/R2 + ... + 1/Rn`
- Each intact branch has the supply voltage across it.
- Branch current: `Ii = Vs / Ri`
- Source current is the sum of branch currents.

Power is calculated as `P = V * I` (equivalently `I²R` or `V²/R`).

## Open-circuit demonstration

- In a series circuit, one open component interrupts the only current path, so all circuit current becomes zero.
- In a parallel circuit, an open branch carries no current but the other intact branches continue to operate.

## Educational limitation

This is a simplified steady-state DC model using an ideal voltage source, ideal wires and fixed linear resistors. It is not a SPICE simulator, wiring guide, or substitute for electrical safety training. Do not connect real circuits based solely on this app.
