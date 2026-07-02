import streamlit as st

def header_home():
    st.html("""
        <div style="display: flex; flex-direction: column; align-items: center; justify-content: center; margin-bottom: 24px; margin-top: 24px;">
            <h1 style='text-align: center; color: #1e293b; font-family: "Outfit", sans-serif; font-size: 2.25rem; font-weight: 800; letter-spacing: -0.025em; margin-top: 12px; line-height: 1.1;'>
                SNAP<span style="color: #2563eb;">CLASS</span>
            </h1>
        </div>   
    """)
    
def header_dashboard():
    st.html("""
        <div style="display: flex; align-items: center; justify-content: center; gap: 12px; margin-bottom: 16px;">
            <h2 style='text-align: left; color: #1e293b; font-family: "Outfit", sans-serif; font-size: 1.75rem; font-weight: 800; letter-spacing: -0.025em; line-height: 1.1; margin: 0;'>
                SNAP<span style="color: #2563eb;">CLASS</span>
            </h2>
        </div>   
    """)
