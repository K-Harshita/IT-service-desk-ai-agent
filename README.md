# IT-service-desk-ai-agent

What this codebase does:
- I have some sample faq data in csv file under Data/faq.csv
- I have an empty ticket file (to begin with) under Tickets/ticket.csv
- This is the starting point of the code (main.py).
- The user inputs the issue they are facing in the textbox
- We log the message and who wrote that message (user/agent) in streamlit's history
- we call the handle_message function inside RouterAgent, which basically determines if this issue has already been seen, or if not, to
    create a new ticket for the issue