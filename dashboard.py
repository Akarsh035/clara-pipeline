import streamlit as st
import json
import os
from pathlib import Path

BASE="outputs/accounts"

st.title("Clara Pipeline Dashboard")

accounts=[d for d in os.listdir(BASE)]

account=st.selectbox("Select Account",accounts)

v1_path=f"{BASE}/{account}/v1/account_memo.json"
v2_path=f"{BASE}/{account}/v2/account_memo.json"
changes_path=f"{BASE}/{account}/changes.json"

col1,col2=st.columns(2)

with col1:
    st.header("v1")
    if os.path.exists(v1_path):
        with open(v1_path) as f:
            st.json(json.load(f))

with col2:
    st.header("v2")
    if os.path.exists(v2_path):
        with open(v2_path) as f:
            st.json(json.load(f))

st.header("Changes")

if os.path.exists(changes_path):
    with open(changes_path) as f:
        st.json(json.load(f))

st.header("Metrics")

total=len(accounts)

changes=0

for acc in accounts:
    p=f"{BASE}/{acc}/changes.json"
    if os.path.exists(p):
        with open(p) as f:
            changes+=len(json.load(f))

st.write("Total accounts:",total)
st.write("Total changes logged:",changes)