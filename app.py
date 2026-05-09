import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="AI Energy Waste Detection System",
    page_icon="⚡",
    layout="wide"
)

st.title("⚡ AI Energy Waste Detection System")
st.write("Upload electricity usage data to detect unusual energy waste patterns.")

uploaded_file = st.file_uploader("Upload energy CSV file", type=["csv"])

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)

    st.subheader("Dataset Preview")
    st.dataframe(df.head())

    df["timestamp"] = pd.to_datetime(df["timestamp"])
    df = df.sort_values("timestamp")

    # Create extra time-based columns
    df["hour"] = df["timestamp"].dt.hour
    df["is_after_hours"] = (df["hour"] >= 20) | (df["hour"] < 7)
    df["day_name"] = df["timestamp"].dt.day_name()
    df["is_weekend"] = df["timestamp"].dt.dayofweek >= 5

    # Calculate normal average energy usage
    average_energy = df["energy_kwh"].mean()

    # Rule-based energy waste detection
    df["energy_waste_detected"] = (
        (
            (df["is_after_hours"] == True)
            & (df["occupancy"] == 0)
            & (df["energy_kwh"] > average_energy)
        )
        |
        (
            (df["is_weekend"] == True)
            & (df["energy_kwh"] > average_energy)
        )
    )

    # Risk level
    df["risk_level"] = "Low"

    df.loc[
        (df["energy_waste_detected"] == True)
        & (df["energy_kwh"] <= average_energy * 1.3),
        "risk_level"
    ] = "Medium"

    df.loc[
        (df["energy_waste_detected"] == True)
        & (df["energy_kwh"] > average_energy * 1.3),
        "risk_level"
    ] = "High"

    # Reason
    df["reason"] = "Normal usage pattern"

    df.loc[
        (df["is_after_hours"] == True)
        & (df["occupancy"] == 0)
        & (df["energy_kwh"] > average_energy),
        "reason"
    ] = "High electricity usage detected after working hours while occupancy is 0"

    df.loc[
        (df["is_weekend"] == True)
        & (df["energy_kwh"] > average_energy),
        "reason"
    ] = "Weekend abnormal electricity usage detected"

    # Suggested action
    df["suggested_action"] = "No action needed"

    df.loc[
        df["energy_waste_detected"] == True,
        "suggested_action"
    ] = "Inspect HVAC, lighting, server room cooling, or equipment schedules"

    # Energy usage chart
    st.subheader("Energy Usage Over Time")

    fig = px.line(
        df,
        x="timestamp",
        y="energy_kwh",
        color="zone",
        title="Energy Consumption Trend with Waste Events"
    )

    waste_points = df[df["energy_waste_detected"] == True]

    fig.add_scatter(
        x=waste_points["timestamp"],
        y=waste_points["energy_kwh"],
        mode="markers",
        marker=dict(size=12, color="red", symbol="x"),
        name="Detected Energy Waste"
    )

    st.plotly_chart(fig, use_container_width=True)

    # Energy waste summary
    total_events = len(df)
    total_waste_events = int(df["energy_waste_detected"].sum())
    high_risk_events = len(df[df["risk_level"] == "High"])

    estimated_wasted_energy = df.loc[
        df["energy_waste_detected"] == True,
        "energy_kwh"
    ].sum()

    if total_events > 0:
        energy_waste_score = (total_waste_events / total_events) * 100
    else:
        energy_waste_score = 0

    # User input for electricity tariff
    tariff_rate = st.number_input(
        "Enter electricity tariff rate per kWh",
        min_value=0.0,
        value=0.50,
        step=0.01
    )

    estimated_cost_waste = estimated_wasted_energy * tariff_rate

        # Estimated savings if company reduces energy waste
    reduction_percentage = st.slider(
        "Select expected energy waste reduction percentage",
        min_value=0,
        max_value=100,
        value=30,
        step=5
    )

    estimated_energy_savings = estimated_wasted_energy * (reduction_percentage / 100)
    estimated_cost_savings = estimated_cost_waste * (reduction_percentage / 100)

    # User input for carbon emission factor
    emission_factor = st.number_input(
        "Enter carbon emission factor per kWh",
        min_value=0.0,
        value=0.584,
        step=0.001
    )

    estimated_carbon_emission = estimated_wasted_energy * emission_factor

    st.subheader("Energy Waste Summary")

    row1_col1, row1_col2, row1_col3, row1_col4 = st.columns(4)

    with row1_col1:
        st.metric("Waste Events", total_waste_events)

    with row1_col2:
        st.metric("High Risk Events", high_risk_events)

    with row1_col3:
        st.metric("Estimated Wasted Energy", f"{estimated_wasted_energy:.2f} kWh")

    with row1_col4:
        st.metric("Energy Waste Score", f"{energy_waste_score:.1f}/100")

    row2_col1, row2_col2, row2_col3, row2_col4 = st.columns(4)

    with row2_col1:
        st.metric("Estimated Cost Waste", f"RM {estimated_cost_waste:.2f}")

    with row2_col2:
        st.metric("Carbon Impact", f"{estimated_carbon_emission:.2f} kg CO₂")

    with row2_col3:
        st.metric("Estimated Energy Savings", f"{estimated_energy_savings:.2f} kWh")

    with row2_col4:
        st.metric("Estimated Cost Savings", f"RM {estimated_cost_savings:.2f}")

            # Risk level distribution chart
    st.subheader("Risk Level Distribution")

    risk_counts = df["risk_level"].value_counts().reset_index()
    risk_counts.columns = ["risk_level", "count"]

    risk_fig = px.pie(
        risk_counts,
        names="risk_level",
        values="count",
        title="Distribution of Energy Risk Levels"
    )

    st.plotly_chart(risk_fig, use_container_width=True)

        # Weekday vs weekend energy usage chart
    st.subheader("Weekday vs Weekend Energy Usage")

    weekend_usage = df.groupby("is_weekend")["energy_kwh"].mean().reset_index()
    weekend_usage["day_type"] = weekend_usage["is_weekend"].map({
        False: "Weekday",
        True: "Weekend"
    })

    weekend_fig = px.bar(
        weekend_usage,
        x="day_type",
        y="energy_kwh",
        title="Average Energy Usage: Weekday vs Weekend",
        labels={
            "day_type": "Day Type",
            "energy_kwh": "Average Energy Usage (kWh)"
        }
    )

    st.plotly_chart(weekend_fig, use_container_width=True)

    # Average energy usage by hour chart
    st.subheader("Average Energy Usage by Hour")

    hourly_usage = df.groupby("hour")["energy_kwh"].mean().reset_index()

    hourly_fig = px.bar(
        hourly_usage,
        x="hour",
        y="energy_kwh",
        title="Average Energy Consumption by Hour",
        labels={
            "hour": "Hour of Day",
            "energy_kwh": "Average Energy Usage (kWh)"
        }
    )

    st.plotly_chart(hourly_fig, use_container_width=True)

    # Smart recommendation summary
    st.subheader("Smart Recommendation Summary")

    waste_events = df[df["energy_waste_detected"] == True]

    if len(waste_events) > 0:
        most_common_zone = waste_events["zone"].mode()[0]
        highest_usage = waste_events["energy_kwh"].max()
        peak_waste_time = waste_events.loc[
            waste_events["energy_kwh"].idxmax(),
            "timestamp"
        ]

        st.warning(
            f"""
            High energy waste was detected in **{most_common_zone}**.

            The highest abnormal usage was **{highest_usage:.2f} kWh** at **{peak_waste_time}**.

            Recommended action: Check HVAC, lighting, server room cooling, or equipment schedules during after-hours or weekend periods.
            """
        )
    else:
        st.success(
            "Energy usage looks normal. No major after-hours or weekend waste pattern was detected."
        )

            # Automatic alert message
    st.subheader("Automatic Energy Waste Alert")

    if len(waste_events) > 0:
        alert_zone = waste_events["zone"].mode()[0]
        alert_count = len(waste_events)
        alert_energy = waste_events["energy_kwh"].sum()
        alert_cost = alert_energy * tariff_rate
        alert_message = f"""
**Energy Waste Alert**

**{alert_count} abnormal energy usage event(s)** were detected in **{alert_zone}**.

**Estimated wasted energy:** {alert_energy:.2f} kWh

**Estimated cost impact:** RM {alert_cost:.2f}

**Main issue:** High electricity usage was detected during after-hours or weekend periods.

**Recommended action:** Please inspect HVAC, lighting, server room cooling, or equipment schedules.
"""

        st.info(alert_message)

    else:
        st.success("No alert generated because no major energy waste events were detected.")

            # Top waste events
    st.subheader("Top Energy Waste Events")

    if len(waste_events) > 0:
        top_waste_events = waste_events.sort_values(
            by="energy_kwh",
            ascending=False
        ).head(5)

        st.dataframe(
            top_waste_events[
                [
                    "timestamp",
                    "building",
                    "zone",
                    "day_name",
                    "energy_kwh",
                    "occupancy",
                    "risk_level",
                    "reason"
                ]
            ]
        )
    else:
        st.success("No top waste events to show.")

    # Detected energy waste events
    st.subheader("Detected Energy Waste Events")

    if len(waste_events) > 0:
        st.error(f"{len(waste_events)} energy waste event(s) detected.")

        anomaly_report = waste_events[
            [
                "timestamp",
                "building",
                "zone",
                "day_name",
                "is_weekend",
                "energy_kwh",
                "temperature",
                "occupancy",
                "risk_level",
                "reason",
                "suggested_action"
            ]
        ]

        st.dataframe(anomaly_report)

        csv_report = anomaly_report.to_csv(index=False).encode("utf-8")

        st.download_button(
            label="Download Energy Waste Report",
            data=csv_report,
            file_name="energy_waste_report.csv",
            mime="text/csv"
        )

    else:
        st.success("No major energy waste events detected.")

    # Basic energy summary
    st.subheader("Basic Energy Summary")

    col_a, col_b, col_c = st.columns(3)

    with col_a:
        st.metric("Total Energy Usage", f"{df['energy_kwh'].sum():.2f} kWh")

    with col_b:
        st.metric("Average Energy Usage", f"{df['energy_kwh'].mean():.2f} kWh")

    with col_c:
        st.metric("Maximum Energy Usage", f"{df['energy_kwh'].max():.2f} kWh")

else:
    st.info("Upload a CSV file to begin.")