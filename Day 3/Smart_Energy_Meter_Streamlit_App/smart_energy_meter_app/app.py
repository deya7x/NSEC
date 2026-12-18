"""Smart Energy Meter & Electricity Consumption Analyser

A teaching-oriented Streamlit application for B.Tech Electrical Engineering students.
All calculations are estimates based on user-entered appliance ratings and usage schedules.
"""

from __future__ import annotations

from io import StringIO
from typing import Iterable

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st


st.set_page_config(
    page_title="Smart Energy Meter | Electrical Engineering Lab",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded",
)

# A little styling to make the app feel like a student-friendly engineering dashboard.
st.markdown(
    """
    <style>
      .block-container {padding-top: 1.5rem; padding-bottom: 2rem;}
      .hero {
        padding: 1.15rem 1.35rem; border-radius: 16px;
        background: linear-gradient(110deg, rgba(30,90,130,.16), rgba(35,160,125,.10));
        border: 1px solid rgba(120,140,160,.25); margin-bottom: 1rem;
      }
      .hero h1 {margin: 0 0 .25rem 0;}
      .small-note {font-size: .88rem; opacity: .8;}
      div[data-testid="stMetric"] {background: rgba(128,128,128,.06); padding: .75rem; border-radius: 12px;}
    </style>
    """,
    unsafe_allow_html=True,
)


SAMPLE_APPLIANCES = [
    {"Appliance": "LED Bulb", "Category": "Lighting", "Quantity": 6, "Power (W)": 9, "Hours/day": 6.0, "Start hour": 18.0},
    {"Appliance": "Ceiling Fan", "Category": "Cooling", "Quantity": 3, "Power (W)": 75, "Hours/day": 10.0, "Start hour": 8.0},
    {"Appliance": "Television", "Category": "Entertainment", "Quantity": 1, "Power (W)": 100, "Hours/day": 4.0, "Start hour": 19.0},
    {"Appliance": "Refrigerator", "Category": "Kitchen", "Quantity": 1, "Power (W)": 180, "Hours/day": 8.0, "Start hour": 0.0},
    {"Appliance": "Air Conditioner", "Category": "Cooling", "Quantity": 1, "Power (W)": 1500, "Hours/day": 6.0, "Start hour": 22.0},
    {"Appliance": "Laptop", "Category": "Electronics", "Quantity": 2, "Power (W)": 65, "Hours/day": 5.0, "Start hour": 10.0},
]

COLUMNS = ["Appliance", "Category", "Quantity", "Power (W)", "Hours/day", "Start hour"]


def initialize_state() -> None:
    if "appliances" not in st.session_state:
        st.session_state.appliances = pd.DataFrame(SAMPLE_APPLIANCES, columns=COLUMNS)


def clean_appliance_table(raw: pd.DataFrame) -> pd.DataFrame:
    """Normalize the editable table and drop completely blank rows."""
    df = raw.copy()
    for col in COLUMNS:
        if col not in df.columns:
            df[col] = None
    df = df[COLUMNS]
    df["Appliance"] = df["Appliance"].fillna("").astype(str).str.strip()
    df["Category"] = df["Category"].fillna("Other").astype(str).str.strip()
    df = df[df["Appliance"] != ""].copy()

    for col in ["Quantity", "Power (W)", "Hours/day", "Start hour"]:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    df["Quantity"] = df["Quantity"].fillna(1).clip(lower=0).round().astype(int)
    df["Power (W)"] = df["Power (W)"].fillna(0).clip(lower=0)
    df["Hours/day"] = df["Hours/day"].fillna(0).clip(lower=0, upper=24)
    df["Start hour"] = df["Start hour"].fillna(0).clip(lower=0, upper=23.99)
    return df.reset_index(drop=True)


def hourly_overlap(start_hour: float, duration: float, hour: int) -> float:
    """Return fraction of an hour that an appliance operates in that hour.

    Usage is represented as one continuous interval from start_hour for duration hours.
    Intervals that cross midnight are split into two intervals.
    """
    duration = max(0.0, min(float(duration), 24.0))
    start = float(start_hour) % 24
    end = start + duration
    intervals: list[tuple[float, float]]
    if duration >= 24:
        intervals = [(0.0, 24.0)]
    elif end <= 24:
        intervals = [(start, end)]
    else:
        intervals = [(start, 24.0), (0.0, end - 24.0)]

    bucket_start, bucket_end = float(hour), float(hour + 1)
    overlap = 0.0
    for left, right in intervals:
        overlap += max(0.0, min(right, bucket_end) - max(left, bucket_start))
    return min(overlap, 1.0)


def calculate_energy(df: pd.DataFrame, days_per_month: int) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Calculate appliance energy and an estimated average hourly load profile."""
    result = df.copy()
    result["Connected load (kW)"] = result["Quantity"] * result["Power (W)"] / 1000
    result["Daily energy (kWh)"] = (
        result["Quantity"] * result["Power (W)"] * result["Hours/day"] / 1000
    )
    result["Monthly energy (kWh)"] = result["Daily energy (kWh)"] * days_per_month

    hourly_rows = []
    for hour in range(24):
        average_watts = 0.0
        for _, row in result.iterrows():
            fraction = hourly_overlap(row["Start hour"], row["Hours/day"], hour)
            average_watts += row["Quantity"] * row["Power (W)"] * fraction
        hourly_rows.append({"Hour": f"{hour:02d}:00", "Hour number": hour, "Average load (kW)": average_watts / 1000})
    return result, pd.DataFrame(hourly_rows)


def progressive_energy_charge(units: float, rates: list[tuple[float | None, float]]) -> float:
    """Calculate progressive slab charges. Each tuple is (upper_limit, rate).

    The final upper_limit should be None for the unlimited slab.
    """
    remaining = max(0.0, float(units))
    lower = 0.0
    charge = 0.0
    for upper, rate in rates:
        if remaining <= 0:
            break
        if upper is None:
            slab_units = remaining
        else:
            slab_units = min(remaining, max(0.0, upper - lower))
        charge += slab_units * rate
        remaining -= slab_units
        if upper is not None:
            lower = upper
    return charge


def money(value: float) -> str:
    return f"₹{value:,.2f}"


initialize_state()

st.markdown(
    """
    <div class="hero">
      <h1>⚡ Smart Energy Meter</h1>
      <div>Build a home or lab appliance profile, estimate energy consumption, and explore ways to reduce the electricity bill.</div>
      <div class="small-note">Teaching simulator · Results are estimates, not calibrated meter readings or an official utility bill.</div>
    </div>
    """,
    unsafe_allow_html=True,
)

with st.sidebar:
    st.header("⚙️ Simulation settings")
    days_per_month = st.number_input("Days in billing month", min_value=1, max_value=31, value=30, step=1)
    st.caption("Tariff settings are illustrative. Change them to match a classroom exercise or local tariff schedule.")
    st.subheader("Illustrative energy tariff")
    rate_1 = st.number_input("First 100 units (₹/kWh)", min_value=0.0, value=4.50, step=0.25)
    rate_2 = st.number_input("Next 200 units (₹/kWh)", min_value=0.0, value=6.00, step=0.25)
    rate_3 = st.number_input("Next 200 units (₹/kWh)", min_value=0.0, value=7.50, step=0.25)
    rate_4 = st.number_input("Above 500 units (₹/kWh)", min_value=0.0, value=9.00, step=0.25)
    fixed_charge = st.number_input("Monthly fixed charge (₹)", min_value=0.0, value=100.0, step=10.0)
    duty_pct = st.number_input("Additional duty / tax (%)", min_value=0.0, max_value=100.0, value=5.0, step=0.5)
    st.divider()
    st.caption("Model assumption: each appliance runs continuously for the entered hours, starting at its selected start time.")
    if st.button("↺ Reset sample appliances", use_container_width=True):
        st.session_state.appliances = pd.DataFrame(SAMPLE_APPLIANCES, columns=COLUMNS)
        st.session_state.pop("appliance_table_editor", None)
        st.rerun()

rates = [(100.0, rate_1), (300.0, rate_2), (500.0, rate_3), (None, rate_4)]

# Appliance configuration
st.subheader("1. Build your appliance list")
st.write("Edit the sample appliances, change their ratings and usage hours, or add your own equipment.")

with st.expander("＋ Add an appliance", expanded=False):
    with st.form("add_appliance_form", clear_on_submit=True):
        f1, f2, f3 = st.columns(3)
        new_name = f1.text_input("Appliance name", placeholder="e.g. Water pump")
        new_category = f2.selectbox("Category", ["Lighting", "Cooling", "Kitchen", "Electronics", "Motor / Pump", "Other"])
        new_qty = f3.number_input("Quantity", min_value=1, max_value=100, value=1)
        f4, f5, f6 = st.columns(3)
        new_power = f4.number_input("Rated power (W)", min_value=0.0, max_value=100000.0, value=500.0, step=10.0)
        new_hours = f5.number_input("Operating hours/day", min_value=0.0, max_value=24.0, value=2.0, step=0.5)
        new_start = f6.number_input("Start hour (0–23)", min_value=0.0, max_value=23.0, value=10.0, step=1.0)
        submitted = st.form_submit_button("Add to appliance list", type="primary")
        if submitted:
            if not new_name.strip():
                st.error("Please enter an appliance name.")
            else:
                new_row = pd.DataFrame([{
                    "Appliance": new_name.strip(), "Category": new_category,
                    "Quantity": int(new_qty), "Power (W)": float(new_power),
                    "Hours/day": float(new_hours), "Start hour": float(new_start),
                }])
                st.session_state.appliances = pd.concat([st.session_state.appliances, new_row], ignore_index=True)
                st.session_state.pop("appliance_table_editor", None)
                st.success(f"Added {new_name.strip()}.")
                st.rerun()

edited = st.data_editor(
    st.session_state.appliances,
    key="appliance_table_editor",
    use_container_width=True,
    hide_index=True,
    num_rows="dynamic",
    column_config={
        "Appliance": st.column_config.TextColumn("Appliance", required=True),
        "Category": st.column_config.SelectboxColumn(
            "Category", options=["Lighting", "Cooling", "Kitchen", "Electronics", "Motor / Pump", "Entertainment", "Other"]
        ),
        "Quantity": st.column_config.NumberColumn("Quantity", min_value=0, step=1, format="%d"),
        "Power (W)": st.column_config.NumberColumn("Rated power (W)", min_value=0.0, step=5.0, format="%.1f"),
        "Hours/day": st.column_config.NumberColumn("Hours/day", min_value=0.0, max_value=24.0, step=0.5, format="%.1f"),
        "Start hour": st.column_config.NumberColumn("Start hour", min_value=0.0, max_value=23.99, step=0.5, format="%.1f"),
    },
)

appliances = clean_appliance_table(edited)
st.session_state.appliances = appliances

if appliances.empty:
    st.warning("Add at least one appliance to calculate energy consumption.")
    st.stop()

calculated, hourly = calculate_energy(appliances, int(days_per_month))

daily_units = float(calculated["Daily energy (kWh)"].sum())
monthly_units = float(calculated["Monthly energy (kWh)"].sum())
connected_load = float(calculated["Connected load (kW)"].sum())
peak_average_load = float(hourly["Average load (kW)"].max())
energy_charge = progressive_energy_charge(monthly_units, rates)
duty = energy_charge * duty_pct / 100
estimated_bill = energy_charge + fixed_charge + duty

st.divider()
st.subheader("2. Your energy dashboard")
metric_cols = st.columns(5)
metric_cols[0].metric("Daily energy", f"{daily_units:,.2f} kWh")
metric_cols[1].metric("Monthly energy", f"{monthly_units:,.1f} kWh")
metric_cols[2].metric("Connected load", f"{connected_load:,.2f} kW")
metric_cols[3].metric("Peak hourly average", f"{peak_average_load:,.2f} kW")
metric_cols[4].metric("Estimated monthly bill", money(estimated_bill))

if peak_average_load > 0 and connected_load > 0:
    st.caption(f"Estimated peak hourly average is {peak_average_load / connected_load:.0%} of the total connected load. Connected load assumes all listed appliances could operate together.")

# Tabs for visual analysis and guided learning

tab_dashboard, tab_whatif, tab_lessons, tab_export = st.tabs([
    "📊 Consumption analysis", "💡 What-if lab", "🎓 Learn the engineering", "⬇️ Export results"
])

with tab_dashboard:
    left, right = st.columns([1.05, 1])
    with left:
        st.markdown("#### Hourly load profile")
        fig_load = px.area(
            hourly, x="Hour", y="Average load (kW)", markers=True,
            labels={"Hour": "Hour of day", "Average load (kW)": "Average load (kW)"},
        )
        fig_load.update_layout(height=350, margin=dict(l=10, r=10, t=25, b=10))
        st.plotly_chart(fig_load, use_container_width=True)
        st.caption("The hourly curve is an estimated average load. Start time and operating hours are simplified continuous schedules.")
    with right:
        st.markdown("#### Monthly energy by appliance")
        by_appliance = calculated.sort_values("Monthly energy (kWh)", ascending=False)
        fig_appliance = px.bar(
            by_appliance, x="Monthly energy (kWh)", y="Appliance", color="Category",
            orientation="h", labels={"Monthly energy (kWh)": "Monthly energy (kWh)"},
        )
        fig_appliance.update_layout(height=350, margin=dict(l=10, r=10, t=25, b=10), yaxis={"categoryorder": "total ascending"})
        st.plotly_chart(fig_appliance, use_container_width=True)

    st.markdown("#### Appliance-level calculation")
    display = calculated[["Appliance", "Category", "Quantity", "Power (W)", "Hours/day", "Connected load (kW)", "Daily energy (kWh)", "Monthly energy (kWh)"]].copy()
    st.dataframe(
        display.style.format({
            "Power (W)": "{:,.1f}", "Connected load (kW)": "{:,.3f}",
            "Daily energy (kWh)": "{:,.3f}", "Monthly energy (kWh)": "{:,.2f}",
        }),
        use_container_width=True, hide_index=True,
    )

    bill_parts = pd.DataFrame({
        "Bill component": ["Progressive energy charge", "Fixed charge", f"Duty / tax ({duty_pct:g}%)"],
        "Amount (₹)": [energy_charge, fixed_charge, duty],
    })
    b1, b2 = st.columns([1, 1])
    with b1:
        st.markdown("#### Estimated bill breakdown")
        st.dataframe(bill_parts.style.format({"Amount (₹)": "₹{:,.2f}"}), use_container_width=True, hide_index=True)
    with b2:
        fig_bill = px.pie(bill_parts, names="Bill component", values="Amount (₹)", hole=0.48)
        fig_bill.update_layout(height=260, margin=dict(l=5, r=5, t=20, b=5), showlegend=True)
        st.plotly_chart(fig_bill, use_container_width=True)

with tab_whatif:
    st.markdown("#### What if you replace conventional bulbs with LEDs?")
    st.write("Change the number of bulbs and operating hours to estimate the energy and bill savings from an LED retrofit.")
    w1, w2, w3, w4 = st.columns(4)
    bulb_count = w1.number_input("Number of bulbs", min_value=1, max_value=200, value=10, step=1, key="bulb_count")
    old_watt = w2.number_input("Conventional bulb (W)", min_value=1.0, max_value=500.0, value=60.0, step=1.0, key="old_watt")
    led_watt = w3.number_input("LED bulb (W)", min_value=1.0, max_value=200.0, value=9.0, step=1.0, key="led_watt")
    bulb_hours = w4.number_input("Hours used per day", min_value=0.0, max_value=24.0, value=6.0, step=0.5, key="bulb_hours")

    old_monthly = bulb_count * old_watt * bulb_hours * days_per_month / 1000
    new_monthly = bulb_count * led_watt * bulb_hours * days_per_month / 1000
    saved_units = old_monthly - new_monthly
    # Treat the selected bulbs as an additional, clearly defined scenario load.
    # The existing appliance profile remains unchanged in both comparisons.
    total_before_retrofit = monthly_units + old_monthly
    total_after_retrofit = monthly_units + new_monthly
    energy_before = progressive_energy_charge(total_before_retrofit, rates)
    energy_after = progressive_energy_charge(total_after_retrofit, rates)
    bill_before_for_retrofit = energy_before + fixed_charge + energy_before * duty_pct / 100
    bill_after = energy_after + fixed_charge + energy_after * duty_pct / 100
    estimated_saving = bill_before_for_retrofit - bill_after

    c1, c2, c3 = st.columns(3)
    c1.metric("Monthly energy saved", f"{saved_units:,.2f} kWh")
    c2.metric("Energy reduction", f"{(saved_units / old_monthly * 100 if old_monthly else 0):.1f}%")
    c3.metric("Estimated bill saving", money(estimated_saving), delta=f"{estimated_saving / bill_before_for_retrofit * 100:.1f}% of bill" if bill_before_for_retrofit else None)

    compare = pd.DataFrame({"Scenario": ["Conventional bulbs", "LED replacement"], "Monthly energy (kWh)": [old_monthly, new_monthly]})
    fig_compare = px.bar(compare, x="Scenario", y="Monthly energy (kWh)", color="Scenario", text_auto=".1f")
    fig_compare.update_layout(height=330, showlegend=False, margin=dict(l=10, r=10, t=25, b=10))
    st.plotly_chart(fig_compare, use_container_width=True)
    if saved_units < 0:
        st.warning("The selected replacement uses more power than the original bulb. Try a lower-wattage LED value.")
    else:
        st.success(f"Replacing {bulb_count} bulbs saves approximately {saved_units:,.2f} kWh over {days_per_month} days, under the assumptions entered.")

    st.markdown("#### Try another engineering question")
    st.info("What happens to energy consumption if an appliance's operating hours are reduced by 20%? Edit its hours/day in the appliance table and compare the dashboard before and after.")

with tab_lessons:
    st.markdown("#### The electrical engineering behind the dashboard")
    st.latex(r"\text{Energy (kWh)} = \frac{\text{Power (W)} \times \text{Time (h)} \times \text{Quantity}}{1000}")
    st.latex(r"\text{Power (W)} = \text{Voltage (V)} \times \text{Current (A)}")
    st.markdown("**Example:** A 75 W fan running for 8 hours consumes:")
    st.latex(r"\frac{75 \times 8}{1000} = 0.6\text{ kWh per day}")
    st.markdown("#### Connected load versus energy consumption")
    st.write("Connected load is the sum of the rated power of the listed appliances. Energy consumption also depends on how long each appliance operates. A high-wattage appliance used briefly may consume less energy than a lower-wattage appliance used for many hours.")
    st.markdown("#### Questions for students")
    st.markdown(
        """
        1. Which appliance contributes the most to monthly energy consumption? Is it necessarily the highest-wattage appliance?
        2. What is the difference between connected load (kW) and energy (kWh)?
        3. Why does changing the start hour change the load profile but not the daily energy total?
        4. What assumptions make this estimate different from an actual electricity meter?
        5. How would you extend the application to use actual smart-meter readings?
        """
    )
    st.warning("Model limitations: actual appliances cycle on and off; motors have starting current and power factor; tariff rules vary by utility; and this simplified model does not calculate reactive energy or maximum demand charges.")

with tab_export:
    st.markdown("#### Download your simulation results")
    export_df = calculated.copy()
    csv_bytes = export_df.to_csv(index=False).encode("utf-8")
    st.download_button(
        "⬇️ Download appliance energy report (CSV)",
        data=csv_bytes,
        file_name="smart_energy_meter_appliance_report.csv",
        mime="text/csv",
        use_container_width=True,
    )
    hourly_csv = hourly.to_csv(index=False).encode("utf-8")
    st.download_button(
        "⬇️ Download hourly load profile (CSV)",
        data=hourly_csv,
        file_name="smart_energy_meter_hourly_load.csv",
        mime="text/csv",
        use_container_width=True,
    )
    st.markdown("#### Reproducibility")
    st.write("The report is based on the appliance values visible in the editable table and the tariff settings in the sidebar. Save the CSV files to compare different experiments.")

st.divider()
st.caption("Smart Energy Meter · Educational simulation for Python and Electrical Engineering · No real meter connection or utility billing integration.")
