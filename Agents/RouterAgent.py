import json
import subprocess
from Agents.TicketAgent import get_ticket_status, create_ticket
from Agents.KnowledgeAgent import answer_from_faq

"""
- This is the file that runs after main.py runs
- The handle_message function is called by main.py
    - calls the route_message function, sends prompt to llm by calling the call_llm function
        - call_llm function runs the model as defined and prints output (decides intent of user's message and returns json)
    - route variable holds this returned json file
    - we define 3 types of intent:
        - if intent is faq, it means this issue can be solved using data present in faq.csv. so we call answer_from_faq function.
        - if intent is create_ticket, it means new ticket has to be created. so we call create_ticket function.
        - if user just wants to check status, then we call get_ticket_status function (user has to enter valid ticket ID).
"""

def route_message(user_message: str) -> dict:
    system_prompt = ("You are an IT service desk router."
                     "Understand and decide on the intent of the user's message and respond in JSON in the following format."
                     "{"
                     "intent: faq | create_ticket | check_status"
                     "category: <category or null> # for example, network, hardware, account"
                     "ticket_id: <id or null>"
                     "}" )
    user_prompt = "user message: " + user_message
    prompt = system_prompt + "\n" + user_prompt
    llm_calling = call_llm(prompt)

    try:
        print(llm_calling)
        return json.loads(llm_calling)
    except Exception as e:
        print(e)
        return {"intent": "faq", "category": None, "ticket_id": None}

def call_llm(prompt: str) -> str:
    try:
        result = subprocess.run(["ollama", "run", "gemma3:1b-50k", prompt], capture_output=True, text=True)
        return result.stdout.strip()
    except Exception as e:
        print(str(e))

def handle_message(user_message: str) -> str:
    route = route_message(user_message)
    intent = route["intent"]

    if intent == "faq":
        return answer_from_faq(user_message)

    if intent == "create_ticket":
        category = route.get("category") or "general"
        ticket_id = create_ticket(user_message, category)
        return f"Ticket with id: {ticket_id} has been created"

    if intent == "check_status":
        ticket_id = route.get("ticket_id") or None
        if not ticket_id:
            return f"Please enter a ticket ID"
        return get_ticket_status(ticket_id)
    return "Invalid intent"