import csv
import os
from Agents.TicketAgent import create_ticket
"""
- This file is called when intent is classified by the llm as "faq"
- We try to find the best matching faq with a very simple word match score algo
    - we count the number of words that match with each of the question in faq and calculate a curr_sum
    - We then get the best_score across all questions based on which has the highest curr_score
    - This faq is the best match for the arg user_message
- We return the answer for that faq
- If best_score is still 0 (no match was found), then we return to the user that no match found and call the create_ticket function.
"""

FAQ_FILEPATH = "./Data/faq.csv"
def load_faq():
    if not os.path.exists(FAQ_FILEPATH):
        return []
    with open(FAQ_FILEPATH, "r") as f:
        reader = csv.DictReader(f)
        return list(reader)

FAQ = load_faq()

def answer_from_faq(user_message):
    user_message = user_message.lower()
    # using a simple scoring technique instead of finding similarity score
    best_score = 0
    best_matched_faq = None
    for faq in FAQ:
        question = faq["question"].lower()
        curr_score = sum(1 for word in user_message.split() if word in question)
        if curr_score > best_score:
            best_score = curr_score
            best_matched_faq = faq

        if best_matched_faq and best_score > 0:
            print("Best matched FAQ: ", best_matched_faq)
            print("answer: ", faq["answer"])
            return best_matched_faq["answer"]
        else:
            print("I don't have an exact answer in the knowledge base. creating a new ticket....")
            return create_ticket(user_message)