#!/usr/bin/env python3
"""
Simple test to verify Streamlit works
"""

import streamlit as st

st.title("🚀 CodeCelix Intern Automation - Test")
st.write("✅ Streamlit is working correctly!")
st.write("🎉 The application is ready to run!")

# Test basic functionality
if st.button("Click me!"):
    st.success("Button clicked successfully!") 