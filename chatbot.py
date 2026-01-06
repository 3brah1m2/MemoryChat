from ai.personal_extractor import extractor
from ai.responder import responder

def chatbot(prompt):
    extractor(prompt)
    return responder(prompt)