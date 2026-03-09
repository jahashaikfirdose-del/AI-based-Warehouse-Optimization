import sqlite3
import numpy as np
import pandas as pd
import streamlit as st
from sklearn.ensemble import RandomForestRegressor
import matplotlib.pyplot as plt

# -----------------------------
# PAGE CONFIG
# -----------------------------
st.set_page_config(
    page_title="AI Warehouse Dashboard",
    layout="wide"
)

# -----------------------------
# DATABASE
# -----------------------------
def init_db():
    conn = sqlite3.connect('warehouse.db')
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS predictions (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        tlp REAL,
        toh REAL,
        staffing REAL,
        predicted_lpn REAL
    )
    """)

    conn.commit()
    conn.close()

# -----------------------------
# AI MODEL
# -----------------------------
def train_model():

    data = {
        "TLP":[10,20,30,40,50,60,100],
        "TOH":[5,10,15,20,25,30,40],
        "Staffing":[2,4,6,8,10,12,20],
        "LPN":[100,205,310,395,510,605,1000]
    }

    df = pd.DataFrame(data)

    X = df[["TLP","TOH","Staffing"]]
    y = df["LPN"]

    model = RandomForestRegressor(n_estimators=100)
    model.fit(X,y)

    return model


init_db()
model = train_model()

# -----------------------------
# TITLE
# -----------------------------
st.title("📦 AI Warehouse Optimization Dashboard")

st.write("Predict warehouse load using AI model")

# -----------------------------
# METRICS
# -----------------------------
col1, col2, col3 = st.columns(3)

col1.metric("AI Model", "Random Forest")
col2.metric("Features Used", "3")
col3.metric("Predictions Stored", "Database")

# -----------------------------
# INPUT
# -----------------------------
st.subheader("Enter Warehouse Data")

c1, c2, c3 = st.columns(3)

with c1:
    tlp = st.number_input("Total Load Processed")

with c2:
    toh = st.number_input("Total Operational Hours")

with c3:
    staffing = st.number_input("Staffing Level")

# -----------------------------
# PREDICTION
# -----------------------------
if st.button("Run AI Prediction"):

    input_data = np.array([[tlp,toh,staffing]])
    prediction = model.predict(input_data)[0]

    st.success(f"Predicted LPN: {round(prediction,2)}")

    conn = sqlite3.connect("warehouse.db")
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO predictions (tlp,toh,staffing,predicted_lpn) VALUES (?,?,?,?)",
        (tlp,toh,staffing,prediction)
    )

    conn.commit()
    conn.close()

# -----------------------------
# HISTORY
# -----------------------------
st.subheader("Prediction History")

conn = sqlite3.connect("warehouse.db")
df = pd.read_sql_query("SELECT * FROM predictions", conn)
conn.close()

if not df.empty:

    st.dataframe(df)

    # -----------------------------
    # GRAPH
    # -----------------------------
    st.subheader("Prediction Graph")

    fig, ax = plt.subplots()

    ax.plot(df["id"], df["predicted_lpn"], marker="o")

    ax.set_xlabel("Prediction Number")
    ax.set_ylabel("Predicted LPN")
    ax.set_title("Warehouse AI Predictions")

    st.pyplot(fig)

    # -----------------------------
    # DOWNLOAD REPORT
    # -----------------------------
    csv = df.to_csv(index=False).encode("utf-8")

    st.download_button(
        "Download Prediction Report",
        csv,
        "warehouse_predictions.csv",
        "text/csv"
    )

else:
    st.info("No predictions yet")