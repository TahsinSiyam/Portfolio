import requests
import streamlit as st
import pandas as pd
from streamlit_autorefresh import st_autorefresh


headers = {
    "User-Agent":"Mozila Firefox 5.0"
}
# Here I have to put the AutoRefresh Logic.

st_autorefresh(interval=1000,key="datarefresh")

response = requests.get("http://api.open-notify.org/iss-now.json",headers=headers)

jdata = response.json()
isspos = jdata["iss_position"]
longt = float(isspos["longitude"])
latit = float(isspos["latitude"])

df = pd.DataFrame({
    'lat':[latit],
    'lon':[longt]
}
)

st.map(df)