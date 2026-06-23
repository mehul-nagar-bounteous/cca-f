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
        add_assistant_message(messages, answer)


def exerciseStructuredOutput(client, model, max_token):
    user_input = input("> ")
    add_user_message(messages, user_input)

    json_system = "Respond only with a raw JSON object. Do not use markdown, code fences, or any explanation. Output must start with { and end with }."
    answer = chat(messages, client, model, max_token, system=json_system)
    answer = answer.strip().removeprefix("```json").removeprefix("```").removesuffix("```").strip()

def add_user_message(messages, text):
    user_message = {"role": "user", "content": text}
    messages.append(user_message)

def add_assistant_message(messages, text):
    assistant_message = {"role": "assistant", "content": text}
    messages.append(assistant_message)

def chat(messages, client, model, max_token, system=None, stop_sequences=None):
    kwargs = {
        "model": model,
        "max_tokens": max_token,
        "messages": messages,
    }
    if system is not None:
        kwargs["system"] = system
    if stop_sequences:
        kwargs["stop_sequences"] = stop_sequences
    with client.messages.stream(**kwargs) as stream:
        for text in stream.text_stream:
            print(text, end="", flush=True)
        print()
        return stream.get_final_message().content[0].text