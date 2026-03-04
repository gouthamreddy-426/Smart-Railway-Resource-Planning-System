import streamlit as st
import pandas as pd
import plotly.express as px
import pickle
import numpy as np
from analysis.recommendation import generate_recommendations

st.set_page_config(page_title="Smart Railway Planner", layout="wide")

st.title("🚆 Smart Railway Resource Planning System")

# -----------------------------
# LOAD DATA
# -----------------------------

df = pd.read_csv("dataset/railway_data.csv")
df["Route"] = df["Source"] + " → " + df["Destination"]

# -----------------------------
# LOAD MODEL + FEATURES
# -----------------------------

model = pickle.load(open("model/model.pkl","rb"))
features = pickle.load(open("model/features.pkl","rb"))

# -----------------------------
# TABS
# -----------------------------

tabs = st.tabs([
    "Overview",
    "Demand Analysis",
    "Demand Prediction",
    "Future Forecast",
    "Recommendations"
])

# -----------------------------
# TAB 1 OVERVIEW
# -----------------------------

with tabs[0]:

    st.header("System Overview")

    col1,col2,col3 = st.columns(3)

    col1.metric("Total Trains", len(df["Train_ID"].unique()))
    col2.metric("Total Passengers", df["Passenger_Count"].sum())
    col3.metric("Average Delay", round(df["Delay"].mean(),2))

    route_demand = df.groupby("Route")["Passenger_Count"].sum().reset_index()

    fig = px.bar(
        route_demand,
        x="Route",
        y="Passenger_Count",
        title="Passenger Demand by Route"
    )

    st.plotly_chart(fig, use_container_width=True)

# -----------------------------
# TAB 2 DEMAND ANALYSIS
# -----------------------------

with tabs[1]:

    st.header("Demand Patterns")

    hour_demand = df.groupby("Hour")["Passenger_Count"].mean().reset_index()

    fig = px.line(
        hour_demand,
        x="Hour",
        y="Passenger_Count",
        markers=True,
        title="Peak Travel Hours"
    )

    st.plotly_chart(fig, use_container_width=True)

    st.subheader("Route Congestion Heatmap")

    pivot = df.pivot_table(
        values="Passenger_Count",
        index="Route",
        columns="Hour",
        aggfunc="mean"
    )

    fig2 = px.imshow(
        pivot,
        aspect="auto",
        title="Route Congestion Heatmap"
    )

    st.plotly_chart(fig2, use_container_width=True)

# -----------------------------
# TAB 3 DEMAND PREDICTION
# -----------------------------

with tabs[2]:

    st.header("Demand Prediction")

    route = st.selectbox(
        "Select Route",
        df["Route"].unique()
    )

    hour = st.slider("Select Hour",0,23,10)

    holiday = st.selectbox("Holiday", [0,1])

    # Split route
    route_split = route.split(" → ")
    source = route_split[0]
    destination = route_split[1]

    sample = pd.DataFrame({
        "Hour":[hour],
        "Coaches":[12],
        "Platform":[3],
        "Delay":[0],
        "Holiday":[holiday],
        "Source":[source],
        "Destination":[destination]
    })

    sample["Route"] = sample["Source"] + "_" + sample["Destination"]

    sample = pd.get_dummies(sample, columns=["Route"])

    # add missing columns
    for col in features:
        if col not in sample:
            sample[col] = 0

    sample = sample[features]

    pred = model.predict(sample)

    st.metric("Predicted Passenger Demand", int(pred[0]))

# -----------------------------
# TAB 4 FUTURE FORECAST
# -----------------------------

with tabs[3]:

    st.header("24 Hour Demand Forecast")

    forecast_hours = list(range(24))

    predictions = []

    for h in forecast_hours:

        sample = pd.DataFrame({
            "Hour":[h],
            "Coaches":[12],
            "Platform":[3],
            "Delay":[0],
            "Holiday":[0],
            "Source":["Hyderabad"],
            "Destination":["Vijayawada"]
        })

        sample["Route"] = sample["Source"] + "_" + sample["Destination"]

        sample = pd.get_dummies(sample, columns=["Route"])

        for col in features:
            if col not in sample:
                sample[col] = 0

        sample = sample[features]

        p = model.predict(sample)

        predictions.append(p[0])

    forecast_df = pd.DataFrame({
        "Hour":forecast_hours,
        "Predicted_Passengers":predictions
    })

    fig = px.line(
        forecast_df,
        x="Hour",
        y="Predicted_Passengers",
        markers=True,
        title="Passenger Demand Forecast"
    )

    st.plotly_chart(fig, use_container_width=True)

# -----------------------------
# TAB 5 RECOMMENDATIONS
# -----------------------------

with tabs[4]:

    st.header("Resource Recommendations")

    rec = generate_recommendations(df)

    st.dataframe(rec)

    st.subheader("Platform Utilization")

    platform_use = df["Platform"].value_counts().reset_index()
    platform_use.columns=["Platform","Trains"]

    fig = px.pie(
        platform_use,
        names="Platform",
        values="Trains",
        title="Platform Utilization"
    )

    st.plotly_chart(fig, use_container_width=True)