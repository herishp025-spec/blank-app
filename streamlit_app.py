from __future__ import annotations

from datetime import date, timedelta

import streamlit as st

st.set_page_config(page_title="IPL Schedule Teller", page_icon="🏏", layout="centered")

# NOTE: This app ships with a local schedule list so it works without external APIs.
# Update this list with official fixtures/results as needed.
IPL_MATCHES = [
    {"date": date(2026, 4, 21), "match": "Mumbai Indians vs Chennai Super Kings"},
    {"date": date(2026, 4, 22), "match": "Royal Challengers Bengaluru vs Rajasthan Royals"},
    {"date": date(2026, 4, 23), "match": "Kolkata Knight Riders vs Sunrisers Hyderabad"},
    {"date": date(2026, 4, 24), "match": "Delhi Capitals vs Punjab Kings"},
    {"date": date(2026, 4, 25), "match": "Gujarat Titans vs Lucknow Super Giants"},
]


@st.cache_data(ttl=86400)
def load_schedule() -> list[dict]:
    """Return IPL fixtures cached for one day (86400s)."""
    return IPL_MATCHES


def find_match(schedule: list[dict], target_date: date) -> str:
    for item in schedule:
        if item["date"] == target_date:
            return item["match"]
    return "No IPL match scheduled."


schedule = load_schedule()
today = date.today()
yesterday = today - timedelta(days=1)
tomorrow = today + timedelta(days=1)

st.title("🏏 IPL Schedule Teller")
st.caption("Shows yesterday's, today's, and tomorrow's IPL match. Data refreshes daily.")

col1, col2, col3 = st.columns(3)
col1.metric("Yesterday", yesterday.strftime("%d %b %Y"))
col2.metric("Today", today.strftime("%d %b %Y"))
col3.metric("Tomorrow", tomorrow.strftime("%d %b %Y"))

st.subheader("Match Snapshot")
st.write(f"**Yesterday ({yesterday.strftime('%d %b')}):** {find_match(schedule, yesterday)}")
st.write(f"**Today ({today.strftime('%d %b')}):** {find_match(schedule, today)}")
st.write(f"**Tomorrow ({tomorrow.strftime('%d %b')}):** {find_match(schedule, tomorrow)}")

st.subheader("Full Loaded Schedule")
st.table(
    [
        {"Date": row["date"].strftime("%d %b %Y"), "Match": row["match"]}
        for row in sorted(schedule, key=lambda x: x["date"])
    ]
)

st.info(
    "Tip: Update the `IPL_MATCHES` list in `streamlit_app.py` with official fixtures/results. "
    "The app cache is set to refresh every 1 day."
)
