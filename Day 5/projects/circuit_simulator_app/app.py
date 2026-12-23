from __future__ import annotations

import math

import matplotlib.pyplot as plt
import pandas as pd
import plotly.express as px
import streamlit as st

from circuit_engine import calculate_circuit, make_voltage_sweep


st.set_page_config(
    page_title="Circuit Simulator | Electrical Engineering Lab",
    page_icon="⚡",
    layout="wide",
)

st.markdown(
    """
    <style>
    .block-container {padding-top: 1.6rem; padding-bottom: 2.5rem;}
    div[data-testid="stMetric"] {
        background: rgba(128,128,128,0.08);
        border: 1px solid rgba(128,128,128,0.18);
        padding: 12px 14px;
        border-radius: 12px;
    }
    .small-note {font-size: 0.88rem; opacity: 0.78;}
    </style>
    """,
    unsafe_allow_html=True,
)


def draw_resistor(ax, x1: float, x2: float, y: float, label: str, value: float, is_open: bool = False):
    """Draw a simple IEC-style zig-zag resistor on a horizontal wire."""
    if is_open:
        mid = (x1 + x2) / 2
        ax.plot([x1, mid - 0.20], [y, y], linewidth=2, color="#D94841")
        ax.plot([mid + 0.20, x2], [y, y], linewidth=2, color="#D94841")
        ax.text(mid, y + 0.28, "OPEN", color="#D94841", ha="center", fontsize=9, weight="bold")
    else:
        lead = 0.18
        ax.plot([x1, x1 + lead], [y, y], linewidth=2, color="#2563EB")
        ax.plot([x2 - lead, x2], [y, y], linewidth=2, color="#2563EB")
        left = x1 + lead
        right = x2 - lead
        xs = [left + (right - left) * i / 8 for i in range(9)]
        ys = [y + (0.14 if i % 2 else -0.14) for i in range(9)]
        ys[0] = y
        ys[-1] = y
        ax.plot(xs, ys, linewidth=2, color="#2563EB")
    mid = (x1 + x2) / 2
    ax.text(mid, y - 0.33, f"{label}  {value:g} Ω", ha="center", va="top", fontsize=9)


def draw_schematic(topology: str, resistances: list[float], open_index: int | None):
    """Create a simple teaching schematic for the selected circuit."""
    n = len(resistances)
    fig, ax = plt.subplots(figsize=(10, 2.7 if topology == "Series" else max(3.2, n * 0.9)))
    ax.set_axis_off()

    if topology == "Series":
        y_top, y_bottom = 1.8, 0.2
        x_left = 0.45
        x_start = 1.05
        element_width = 1.35
        gap = 0.28
        x_positions = [x_start + i * (element_width + gap) for i in range(n)]
        x_end = x_positions[-1] + element_width + 0.45

        # Circuit loop and source symbol.
        ax.plot([x_left, x_start], [y_top, y_top], color="#64748B", linewidth=2)
        ax.plot([x_left, x_left], [y_bottom, 0.82], color="#64748B", linewidth=2)
        ax.plot([x_left, x_left], [1.18, y_top], color="#64748B", linewidth=2)
        ax.plot([x_left - 0.20, x_left + 0.20], [1.08, 1.08], color="#16A34A", linewidth=2.5)
        ax.plot([x_left - 0.12, x_left + 0.12], [0.91, 0.91], color="#16A34A", linewidth=2.5)
        ax.text(x_left - 0.28, 1.27, "+", fontsize=10, color="#16A34A", weight="bold")
        ax.text(x_left - 0.26, 0.68, "−", fontsize=10, color="#16A34A", weight="bold")
        ax.text(x_left - 0.05, 0.48, "DC source", fontsize=8, ha="center", color="#64748B")

        for i, (x, resistance) in enumerate(zip(x_positions, resistances)):
            if i > 0:
                ax.plot([x_positions[i - 1] + element_width, x], [y_top, y_top], color="#64748B", linewidth=2)
            draw_resistor(ax, x, x + element_width, y_top, f"R{i + 1}", resistance, i == open_index)
        ax.plot([x_positions[-1] + element_width, x_end], [y_top, y_top], color="#64748B", linewidth=2)
        ax.plot([x_end, x_end], [y_bottom, y_top], color="#64748B", linewidth=2)
        ax.plot([x_left, x_end], [y_bottom, y_bottom], color="#64748B", linewidth=2)
        ax.set_xlim(0, x_end + 0.4)
        ax.set_ylim(-0.25, 2.35)

    else:
        x_left, x_right = 1.0, 6.4
        y_positions = [0.8 + i * 1.05 for i in range(n)]
        y_bottom = 0.15
        y_top = y_positions[-1] + 0.65
        ax.plot([x_left, x_left], [y_bottom, y_top], color="#64748B", linewidth=2)
        ax.plot([x_right, x_right], [y_bottom, y_top], color="#64748B", linewidth=2)

        for i, (y, resistance) in enumerate(zip(y_positions, resistances)):
            ax.plot([x_left, 2.0], [y, y], color="#64748B", linewidth=2)
            draw_resistor(ax, 2.0, 5.4, y, f"R{i + 1}", resistance, i == open_index)
            ax.plot([5.4, x_right], [y, y], color="#64748B", linewidth=2)

        # Source symbol connects the two parallel rails below the branches.
        source_y = y_bottom - 0.03
        ax.plot([x_left, 3.05], [source_y, source_y], color="#64748B", linewidth=2)
        ax.plot([3.05, 3.05], [source_y - 0.14, source_y + 0.14], color="#16A34A", linewidth=2.5)
        ax.plot([3.30, 3.30], [source_y - 0.09, source_y + 0.09], color="#16A34A", linewidth=2.5)
        ax.plot([3.30, x_right], [source_y, source_y], color="#64748B", linewidth=2)
        ax.text(3.18, source_y - 0.28, "DC source", fontsize=8, ha="center", color="#64748B")
        ax.set_xlim(0.4, 7.0)
        ax.set_ylim(-0.65, y_top + 0.45)

    fig.tight_layout(pad=0.6)
    return fig


def fmt_resistance(value: float) -> str:
    return "∞ (open circuit)" if math.isinf(value) else f"{value:,.2f} Ω"


def fmt_current(value: float) -> str:
    return f"{value:,.4f} A" if abs(value) < 1 else f"{value:,.3f} A"


st.title("⚡ DC Circuit Simulator")
st.caption("An interactive learning lab for series and parallel resistor circuits")
st.write(
    "Change the source voltage and resistor values, switch circuit arrangements, "
    "and observe how voltage, current and power respond."
)

with st.sidebar:
    st.header("🛠️ Circuit controls")
    topology = st.radio("Circuit arrangement", ["Series", "Parallel"], horizontal=True)
    supply_voltage = st.number_input(
        "DC supply voltage (V)", min_value=0.0, max_value=240.0, value=12.0, step=1.0
    )
    resistor_count = st.slider("Number of resistors", min_value=1, max_value=5, value=3)
    defaults = [100.0, 220.0, 330.0, 470.0, 1000.0]
    resistances: list[float] = []
    st.subheader("Resistor values")
    for i in range(resistor_count):
        resistance = st.number_input(
            f"R{i + 1} resistance (Ω)",
            min_value=0.1,
            max_value=100_000.0,
            value=defaults[i],
            step=10.0,
            key=f"resistor_{i + 1}",
        )
        resistances.append(float(resistance))

    fault_options = ["No fault"] + [f"R{i + 1} is open" for i in range(resistor_count)]
    fault_choice = st.selectbox("Fault simulation", fault_options, help="An open circuit breaks the current path.")
    open_index = None if fault_choice == "No fault" else fault_options.index(fault_choice) - 1

    st.divider()
    st.caption("Model assumptions: ideal DC source, ideal wires and fixed ohmic resistors.")

try:
    result = calculate_circuit(topology, float(supply_voltage), resistances, open_index)
except ValueError as exc:
    st.error(str(exc))
    st.stop()

builder_tab, results_tab, experiment_tab, learn_tab = st.tabs(
    ["🔧 Circuit builder", "📊 Results & analysis", "🧪 Experiment lab", "📘 Learn & quiz"]
)

with builder_tab:
    left, right = st.columns([1.45, 1])
    with left:
        st.subheader(f"{topology} resistor circuit")
        schematic = draw_schematic(topology, resistances, open_index)
        st.pyplot(schematic, use_container_width=True)
        plt.close(schematic)
        st.caption("Simplified conceptual schematic. It is not a wiring or construction diagram.")
    with right:
        st.subheader("What is happening?")
        if open_index is not None:
            if topology == "Series":
                st.warning(
                    f"R{open_index + 1} is open. A series circuit has only one current path, "
                    "so the entire circuit current becomes zero."
                )
            else:
                st.warning(
                    f"R{open_index + 1} is an open branch. That branch carries no current, "
                    "but the other parallel branches continue to operate."
                )
        elif topology == "Series":
            st.info(
                "There is one path for current. The same current flows through every resistor, "
                "and the supply voltage is divided across the resistors."
            )
        else:
            st.info(
                "Each resistor is connected across the same two supply nodes. "
                "Every healthy branch receives the same voltage, while branch currents can differ."
            )
        st.markdown("**Try changing:**")
        st.markdown(
            "- Increase one resistance and observe the current.\n"
            "- Switch between Series and Parallel.\n"
            "- Introduce an open-circuit fault and compare its effect."
        )
        st.metric("Number of resistors", f"{len(resistances)}")
        st.metric("Source voltage", f"{supply_voltage:.2f} V")

with results_tab:
    st.subheader("Circuit measurements")
    equivalent_display = "∞ Ω" if math.isinf(result["equivalent_resistance"]) else f"{result['equivalent_resistance']:.2f} Ω"
    m1, m2, m3, m4 = st.columns(4)
    m1.metric("Equivalent resistance", equivalent_display)
    m2.metric("Total source current", fmt_current(result["source_current"]))
    m3.metric("Total power", f"{result['total_power']:.3f} W")
    m4.metric("Supply voltage", f"{supply_voltage:.2f} V")

    rows = []
    for item in result["resistors"]:
        rows.append(
            {
                "Component": item["name"],
                "Resistance (Ω)": item["resistance"],
                "Status": item["status"],
                "Voltage (V)": item["voltage"],
                "Current (A)": item["current"],
                "Power (W)": item["power"],
            }
        )
    dataframe = pd.DataFrame(rows)
    st.markdown("#### Resistor-wise results")
    st.dataframe(
        dataframe.style.format(
            {
                "Resistance (Ω)": "{:.2f}",
                "Voltage (V)": "{:.3f}",
                "Current (A)": "{:.4f}",
                "Power (W)": "{:.4f}",
            }
        ),
        use_container_width=True,
        hide_index=True,
    )

    chart_left, chart_right = st.columns(2)
    with chart_left:
        fig_current = px.bar(
            dataframe,
            x="Component",
            y="Current (A)",
            title="Current through each resistor",
            text_auto=".3f",
        )
        fig_current.update_layout(yaxis_title="Current (A)", xaxis_title="")
        st.plotly_chart(fig_current, use_container_width=True)
    with chart_right:
        fig_power = px.bar(
            dataframe,
            x="Component",
            y="Power (W)",
            title="Power dissipated by each resistor",
            text_auto=".3f",
        )
        fig_power.update_layout(yaxis_title="Power (W)", xaxis_title="")
        st.plotly_chart(fig_power, use_container_width=True)

    st.markdown("#### Check the circuit laws")
    if topology == "Series":
        voltage_sum = sum(item["voltage"] for item in result["resistors"])
        st.write(f"Sum of resistor voltages: **{voltage_sum:.3f} V**")
        st.write(f"Supply voltage: **{supply_voltage:.3f} V**")
        st.success("KVL check passed: the resistor voltage drops add up to the source voltage." if math.isclose(voltage_sum, supply_voltage, abs_tol=1e-6) else "Check voltage drops and the open-circuit condition.")
        st.write("Series current is the same through every component in the unbroken path.")
    else:
        branch_current_sum = sum(item["current"] for item in result["resistors"])
        st.write(f"Sum of branch currents: **{branch_current_sum:.4f} A**")
        st.write(f"Source current: **{result['source_current']:.4f} A**")
        st.success("KCL check passed: source current equals the sum of branch currents." if math.isclose(branch_current_sum, result["source_current"], abs_tol=1e-6) else "Check the branch-current calculations.")
        st.write("All parallel branches share the same terminal voltage in this ideal model.")

    resistor_power = sum(item["power"] for item in result["resistors"])
    st.write(f"Power balance: resistor power = **{resistor_power:.4f} W**, source power = **{result['total_power']:.4f} W**.")

with experiment_tab:
    st.subheader("Experiment 1 — Ohm's law voltage sweep")
    st.write("Increase the supply voltage and observe how source current and total power change for the selected circuit.")
    max_voltage = st.slider("Maximum test voltage (V)", min_value=1, max_value=240, value=max(12, int(supply_voltage)))
    sweep_data = pd.DataFrame(
        make_voltage_sweep(topology, resistances, float(max_voltage), steps=30, open_index=open_index)
    )
    sweep_left, sweep_right = st.columns(2)
    with sweep_left:
        fig_vi = px.line(sweep_data, x="Voltage (V)", y="Source current (A)", markers=True, title="Source voltage vs source current")
        st.plotly_chart(fig_vi, use_container_width=True)
    with sweep_right:
        fig_vp = px.line(sweep_data, x="Voltage (V)", y="Total power (W)", markers=True, title="Source voltage vs total power")
        st.plotly_chart(fig_vp, use_container_width=True)
    st.caption("For fixed resistances, current changes linearly with voltage. Total power follows P = V × I.")

    st.divider()
    st.subheader("Experiment 2 — Same resistors, different arrangements")
    st.write("Compare the selected resistors in series and in parallel (without a simulated fault).")
    series_result = calculate_circuit("Series", float(supply_voltage), resistances)
    parallel_result = calculate_circuit("Parallel", float(supply_voltage), resistances)
    compare = pd.DataFrame(
        [
            {"Arrangement": "Series", "Equivalent resistance (Ω)": series_result["equivalent_resistance"], "Source current (A)": series_result["source_current"], "Total power (W)": series_result["total_power"]},
            {"Arrangement": "Parallel", "Equivalent resistance (Ω)": parallel_result["equivalent_resistance"], "Source current (A)": parallel_result["source_current"], "Total power (W)": parallel_result["total_power"]},
        ]
    )
    st.dataframe(compare.style.format({"Equivalent resistance (Ω)": "{:.3f}", "Source current (A)": "{:.4f}", "Total power (W)": "{:.3f}"}), use_container_width=True, hide_index=True)
    fig_compare = px.bar(compare.melt(id_vars="Arrangement", var_name="Measurement", value_name="Value"), x="Measurement", y="Value", color="Arrangement", barmode="group", title="Series vs parallel comparison")
    st.plotly_chart(fig_compare, use_container_width=True)

    st.divider()
    st.subheader("Quick engineering challenge")
    st.markdown("**A 12 V source is connected to two 100 Ω resistors in parallel. What is the total source current?**")
    answer = st.radio("Choose an answer", ["0.06 A", "0.12 A", "0.24 A", "1.20 A"], horizontal=True, key="parallel_quiz")
    if st.button("Check answer"):
        if answer == "0.24 A":
            st.success("Correct! Each branch draws 12/100 = 0.12 A. The source supplies 0.12 + 0.12 = 0.24 A.")
        else:
            st.info("Not quite. First calculate the current in one branch using I = V/R, then add the two branch currents.")

with learn_tab:
    st.subheader("Formula sheet")
    col1, col2 = st.columns(2)
    with col1:
        st.markdown("#### Ohm's law")
        st.latex(r"V = I \times R")
        st.markdown("#### Series resistors")
        st.latex(r"R_{eq} = R_1 + R_2 + \cdots + R_n")
        st.latex(r"I_1 = I_2 = \cdots = I_n")
        st.latex(r"V_s = V_1 + V_2 + \cdots + V_n")
    with col2:
        st.markdown("#### Parallel resistors")
        st.latex(r"\frac{1}{R_{eq}} = \frac{1}{R_1} + \frac{1}{R_2} + \cdots + \frac{1}{R_n}")
        st.latex(r"V_1 = V_2 = \cdots = V_n")
        st.latex(r"I_s = I_1 + I_2 + \cdots + I_n")
        st.markdown("#### Electrical power")
        st.latex(r"P = V \times I = I^2R = \frac{V^2}{R}")

    st.divider()
    st.subheader("Key ideas")
    with st.expander("Why is series equivalent resistance larger?"):
        st.write("Resistors in series add to the opposition to current. The same current must pass through each resistor, so the equivalent resistance is the sum of their values.")
    with st.expander("Why is parallel equivalent resistance smaller than the smallest branch?"):
        st.write("A parallel arrangement provides additional paths for current. Adding branches increases total conductance, so equivalent resistance decreases.")
    with st.expander("What does an open circuit do?"):
        st.write("An open circuit breaks a conducting path. In series, one break stops current everywhere. In parallel, an open branch stops current only in that branch; other complete branches can still conduct.")
    with st.expander("What assumptions does this simulator make?"):
        st.write("It assumes a steady-state ideal DC source, ideal wires and fixed linear resistors. It does not model AC, transients, temperature effects, resistor tolerances, source limits or real component failure behaviour.")

st.divider()
st.caption("Educational simulator only. Do not use this simplified model as a wiring guide or for designing live electrical circuits. Real electrical work should be supervised by a qualified person.")
