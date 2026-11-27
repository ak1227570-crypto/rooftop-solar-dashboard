import streamlit as st

st.title("Rooftop Solar Sizing Test - Streamlit")
kw = st.slider("Select Solar System Size (kW)", 1, 20, 5)
st.write(f"Selected System Size: {kw} kW")