from pathlib import Path
import streamlit as st

st.set_page_config(page_title="Anubhav & Charu", page_icon="🌹")

# Make the invitation fill the whole phone screen
st.html("""<style>
iframe {position:fixed; inset:0; width:100vw !important;
        height:100dvh !important; border:0; z-index:999999;}
</style>""")

st.iframe(Path("anubhav-charu-invite-final.html"), height=800)
