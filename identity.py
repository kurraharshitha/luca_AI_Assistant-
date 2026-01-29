def enforce_identity(user_input, model_output):
    identity_questions = [
        "who are you",
        "your name",
        "what is your name",
        "who created you"
    ]

    if any(q in user_input.lower() for q in identity_questions):
        return "I am LUCA, a voice assistant developed by 10X Technologies."

    return model_output

