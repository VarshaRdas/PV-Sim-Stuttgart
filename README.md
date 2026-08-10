# PV Generator

A small Python project for simulating photovoltaic (PV) power generation near
Stuttgart, Germany using [`pvlib`](https://pvlib-python.readthedocs.io/).

The repository contains a few exploratory scripts that estimate solar irradiance,
PV module output, inverter AC output, and daily energy production for clear-sky
conditions.

## What This Project Does

- Defines a PV system for a fixed location in Stuttgart.
- Generates clear-sky irradiance data for a selected day or time window.
- Loads realistic module and inverter definitions from pvlib's SAM databases.
- Runs a PV performance model using `pvlib.modelchain.ModelChain`.
- Plots estimated AC power output over time.
- Calculates total estimated daily energy production in kWh.

## Repository Structure

```text
.
|-- pv_model.py        # Main, most polished PV simulation script
|-- pv_generator.py    # Experimental ModelChain simulation script
|-- generator.py       # Earlier lower-level PV calculation script
|-- requirements.txt   # Python dependencies
`-- README.md
```

## Main Script

The recommended entry point is:

```bash
python pv_model.py
```

`pv_model.py` simulates a 3 kWp PV system in Stuttgart for a clear day on
`2025-07-22`, using 10-minute intervals. It displays a plot of estimated AC
power and prints a short summary including:

- location
- system peak power
- selected module and inverter
- peak AC power output
- total estimated daily energy production

## Setup

Create and activate a virtual environment:

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the main simulation:

```bash
python pv_model.py
```

## Notes and Limitations

- The current simulations mostly use clear-sky weather data, so results are
  idealized and do not include clouds or historical measured weather.
- `pv_generator.py` includes commented-out PVGIS hourly weather code that could
  be extended for more realistic simulations.
- `generator.py` contains an earlier manual workflow and may need cleanup before
  being used as a primary script.
- The project currently displays plots interactively with Matplotlib instead of
  saving output files automatically.
