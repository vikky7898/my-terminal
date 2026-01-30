import streamlit as st
import subprocess
import os

st.set_page_config(page_title="Terminal", layout="wide")
st.title("🖥️ Web Terminal")

# System Info
st.sidebar.header("System Info")
st.sidebar.code(f"""
OS: {os.uname().sysname}
Node: {os.uname().nodename}
User: {os.getenv('USER', 'unknown')}
Home: {os.getenv('HOME', 'unknown')}
""")

# Terminal
cmd = st.text_input("Enter command:", "whoami")

if st.button("Run") or cmd:
    try:
        result = subprocess.run(
            cmd, 
            shell=True, 
            capture_output=True, 
            text=True, 
            timeout=30
        )
        st.code(result.stdout or result.stderr or "No output")
    except Exception as e:
        st.error(f"Error: {e}")

# Quick Commands
st.subheader("Quick Commands")
col1, col2, col3, col4 = st.columns(4)

if col1.button("free -h"):
    r = subprocess.run("free -h", shell=True, capture_output=True, text=True)
    st.code(r.stdout)

if col2.button("df -h"):
    r = subprocess.run("df -h", shell=True, capture_output=True, text=True)
    st.code(r.stdout)

if col3.button("ps aux"):
    r = subprocess.run("ps aux | head -20", shell=True, capture_output=True, text=True)
    st.code(r.stdout)

if col4.button("env"):
    r = subprocess.run("env", shell=True, capture_output=True, text=True)
    st.code(r.stdout)
