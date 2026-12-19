"""Streamlit front end for the rule-based financial chatbot."""
import streamlit as st

from chatbot import SAMPLE_CSV, load_sample_bot

st.title("Financial Chatbot (Prototype)")
st.caption("BCG GenAI job simulation: rule-based answers from sample financial figures")

bot = load_sample_bot()

question = st.selectbox("Pick a question", bot.supported)
custom = st.text_input("…or type your own")

if st.button("Ask"):
    st.write(bot.reply(custom or question))

with st.expander("Sample data used"):
    st.code(SAMPLE_CSV, language="csv")
