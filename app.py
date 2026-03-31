import streamlit as st

st.title("AI DDR Report Generator")

st.write("Upload Inspection and Thermal Reports")

inspection_file = st.file_uploader("Upload Inspection Report", type=["pdf"])
thermal_file = st.file_uploader("Upload Thermal Report", type=["pdf"])

if inspection_file and thermal_file:
    st.success("Files uploaded successfully!")
    st.write("DDR report generation demo working ✅")