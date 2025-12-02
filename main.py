"""
What this codebase does:
- I have some sample faq data in csv file under Data/faq.csv
- I have an empty ticket file (to begin with) under Tickets/ticket.csv
- This is the starting point of the code (main.py).
- The user inputs the issue they are facing in the textbox
- We log the message and who wrote that message (user/agent) in streamlit's history
- we call the handle_message function inside RouterAgent, which basically determines if this issue has already been seen, or if not, to
    create a new ticket for the issue
"""

import streamlit as st
from Agents.RouterAgent import handle_message

st.title("Mini IT Service Desk Agent")

if "history" not in st.session_state:
    st.session_state.history = []

user_message = st.text_input("Describe the issue you are facing", key="user_message")
submit_button = st.button("Submit")

if submit_button and user_message:
    st.session_state.history.append(("user", user_message))
    reply = handle_message(user_message)
    print("reply: ", reply)
    st.session_state.history.append(("agent", reply))

for role, message in st.session_state.history:
    if role == "agent":
        st.markdown(message)
