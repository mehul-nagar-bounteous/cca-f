messages = []

system_prompt = """
You are a patient math tutor.
Do not directly answer a student's questions.
Guide them to a solution step by step.
"""

def exercise(client, model, max_token):
    while True:
        user_input = input("> ")
        add_user_message(messages, user_input)
        answer = chat(messages, client, model, max_token, system=system_prompt)
        print(answer)
        add_assistant_message(messages, answer)


def add_user_message(messages, text):
    user_message = {"role": "user", "content": text}
    messages.append(user_message)

def add_assistant_message(messages, text):
    assistant_message = {"role": "assistant", "content": text}
    messages.append(assistant_message)

def chat(messages, client, model, max_token, system=None):
    kwargs = {
        "model": model,
        "max_tokens": max_token,
        "messages": messages,
        #"temprature": temprature
    }
    if system is not None:
        kwargs["system"] = system
    message = client.messages.create(**kwargs)
    return message.content[0].text