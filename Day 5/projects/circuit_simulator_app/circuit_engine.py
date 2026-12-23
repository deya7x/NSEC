"""Core DC circuit calculations for the Streamlit Circuit Simulator.

The model assumes an ideal DC voltage source and ideal ohmic resistors.
It is intended for introductory education, not for designing or validating
real electrical installations.
"""

from __future__ import annotations

from math import inf
from typing import Any


def calculate_circuit(
    topology: str,
    supply_voltage: float,
    resistances: list[float],
    open_index: int | None = None,
) -> dict[str, Any]:
    """Calculate a simple series or parallel resistor circuit.

    Args:
        topology: "Series" or "Parallel".
        supply_voltage: Non-negative ideal DC source voltage in volts.
        resistances: Positive resistor values in ohms.
        open_index: Optional zero-based index of a resistor with an open-circuit fault.

    Returns:
        A dictionary containing equivalent resistance, source current and power,
        plus a result dictionary for each resistor.
    """
    normalized = topology.strip().lower()
    if normalized not in {"series", "parallel"}:
        raise ValueError("topology must be 'Series' or 'Parallel'.")
    if supply_voltage < 0:
        raise ValueError("Supply voltage cannot be negative.")
    if not resistances:
        raise ValueError("Add at least one resistor.")
    if any(r <= 0 for r in resistances):
        raise ValueError("All resistance values must be greater than zero.")
    if open_index is not None and not 0 <= open_index < len(resistances):
        raise ValueError("open_index is outside the resistor list.")

    resistor_results: list[dict[str, Any]] = []

    if normalized == "series":
        if open_index is not None:
            equivalent_resistance = inf
            source_current = 0.0
            for i, resistance in enumerate(resistances):
                is_open = i == open_index
                resistor_results.append(
                    {
                        "name": f"R{i + 1}",
                        "resistance": resistance,
                        "status": "OPEN" if is_open else "No current (series path open)",
                        "voltage": supply_voltage if is_open else 0.0,
                        "current": 0.0,
                        "power": 0.0,
                    }
                )
        else:
            equivalent_resistance = sum(resistances)
            source_current = supply_voltage / equivalent_resistance
            for i, resistance in enumerate(resistances):
                voltage = source_current * resistance
                power = source_current**2 * resistance
                resistor_results.append(
                    {
                        "name": f"R{i + 1}",
                        "resistance": resistance,
                        "status": "Connected",
                        "voltage": voltage,
                        "current": source_current,
                        "power": power,
                    }
                )

    else:  # Parallel
        active = [
            resistance
            for i, resistance in enumerate(resistances)
            if i != open_index
        ]
        if not active:
            equivalent_resistance = inf
            source_current = 0.0
        else:
            equivalent_resistance = 1.0 / sum(1.0 / r for r in active)
            source_current = supply_voltage / equivalent_resistance

        for i, resistance in enumerate(resistances):
            is_open = i == open_index
            current = 0.0 if is_open else supply_voltage / resistance
            power = 0.0 if is_open else supply_voltage**2 / resistance
            resistor_results.append(
                {
                    "name": f"R{i + 1}",
                    "resistance": resistance,
                    "status": "OPEN" if is_open else "Connected",
                    "voltage": supply_voltage,
                    "current": current,
                    "power": power,
                }
            )

    total_power = supply_voltage * source_current
    return {
        "topology": "Series" if normalized == "series" else "Parallel",
        "supply_voltage": supply_voltage,
        "equivalent_resistance": equivalent_resistance,
        "source_current": source_current,
        "total_power": total_power,
        "resistors": resistor_results,
        "open_index": open_index,
    }


def make_voltage_sweep(
    topology: str,
    resistances: list[float],
    max_voltage: float,
    steps: int = 25,
    open_index: int | None = None,
) -> list[dict[str, float]]:
    """Return source-voltage/current/power points for an Ohm's law sweep."""
    if steps < 2:
        raise ValueError("steps must be at least 2")
    points = []
    for step in range(steps + 1):
        voltage = max_voltage * step / steps
        result = calculate_circuit(topology, voltage, resistances, open_index)
        points.append(
            {
                "Voltage (V)": voltage,
                "Source current (A)": result["source_current"],
                "Total power (W)": result["total_power"],
            }
        )
    return points
