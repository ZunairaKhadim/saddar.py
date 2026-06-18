import streamlit as st
import pandas as pd

st.set_page_config(page_title="Saddar Lahore Map Explorer", layout="wide")

# ---------------- DATA (REALISTIC LAHORE AREA POINTS) ----------------
data = [
    {
        "name": "Saddar Bazaar",
        "category": "Market",
        "lat": 31.5602,
        "lon": 74.3480
    },
    {
        "name": "Food Street Saddar Area",
        "category": "Food",
        "lat": 31.5610,
        "lon": 74.3492
    },
    {
        "name": "Lahore Railway Station",
        "category": "Transport",
        "lat": 31.5656,
        "lon": 74.3080
    },
    {
        "name": "Mall Road Lahore",
        "category": "History / Market",
        "lat": 31.5580,
        "lon": 74.3290
    },
    {
        "name": "Rickshaw Stand Saddar",
        "category": "Transport",
        "lat": 31.5590,
        "lon": 74.3472
    },
    {
        "name": "Anarkali Bazaar",
        "category": "Market",
        "lat": 31.5630,
        "lon": 74.3110
    }
]

df = pd.DataFrame(data)

# ---------------- UI ----------------
st.title("🗺️ Saddar Lahore Explorer Map")
st.write("Explore real locations of Saddar Lahore and nearby famous areas.")

# ---------------- FILTER ----------------
category = st.selectbox("Select Category", ["All", "Market", "Food", "Transport", "History / Market"])

if category != "All":
    df = df[df["category"] == category]

# ---------------- LIST ----------------
st.subheader("📍 Places List")

for i in df.itertuples():
    st.write(f"📌 **{i.name}** ({i.category})")

# ---------------- MAP ----------------
st.subheader("🗺️ Interactive Map")

st.map(df[["lat", "lon"]])
