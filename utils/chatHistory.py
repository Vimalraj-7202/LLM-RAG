conversation_history = []

def get_user_questions():
    questions = []
    for message in conversation_history:
        if message.role == "user":
            questions.append(message.parts[0].text)
    return questions

def clearHistory():
    conversation_history.clear()

def get_recent_history():
    return conversation_history[-10:]
