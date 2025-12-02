import csv
import os

"""
- This file is used to create a new ticket. 
- createTicket/get_ticket_status are the first function called, depending on what the llm classified the intent to be.
    - create_ticket: We fill in all the necessary details passed in as arg, append this new ticket into tickets, and return the new ticket ID.
    - get_ticket_status: if ID present in tickets, we return the status.
"""


TICKET_FILE = "./Tickets/tickets.json"

def read_tickets():
    if not os.path.isfile(TICKET_FILE):
        return []
    with open(TICKET_FILE, "r") as f:
        reader = csv.DictReader(f)
        return list(reader)

def write_tickets(rows):
    FIELDS = ["id", "summary", "category", "priority", "status"]
    with open(TICKET_FILE, "w", newline="" ) as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(rows)

def create_ticket(summary: str, category: str="general", priority: str="medium") -> str:
    tickets = read_tickets()
    new_id = len(tickets) + 1
    new_ticket = {
        "id": str(new_id),
        "summary": summary,
        "category": category,
        "priority": priority,
        "status": "open"
    }
    tickets.append(new_ticket)
    write_tickets(tickets)

    return str(new_id)

def get_ticket_status(ticket_id: str) -> str:
    tickets = read_tickets()
    for ticket in tickets:
        if ticket["id"] == ticket_id:
            return f"Ticket {ticket_id} is {ticket['status']}"
    return f"I can't find ticket {ticket_id}"