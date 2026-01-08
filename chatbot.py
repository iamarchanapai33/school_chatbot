import os
from nlp_utils import NLPModel

# Get path to CSV inside app folder
current_dir = os.path.dirname(__file__)
faq_path = os.path.join(current_dir, "intent_faq.csv")  # use new CSV

# Load FAQ model
model = NLPModel(faq_path)

# Short-term chat memory
conversation_history = []

def chat(user_input: str):
    """Return chatbot answer for a given user input."""
    conversation_history.append(user_input)

    # Combine last 3 messages for context
    combined_input = " ".join(conversation_history[-3:])

    # Get response from NLP model
    response = model.get_response(combined_input)

    return response

