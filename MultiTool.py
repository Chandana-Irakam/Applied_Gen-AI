import re
import datetime
import pytz
from transformers import pipeline

llm = pipeline(
    "text-generation",
    model="google/flan-t5-large",
    max_new_tokens=128
)

print("Multi-Tool AI Assistant Ready!")

def calculator_tool(text):
    try:
        expression = re.findall(r"[0-9\.\+\-\*/\(\) ]+", text)
        expression = "".join(expression).strip()
        return str(eval(expression))
    except:
        return "Calculation error."

def time_tool():
    ist = pytz.timezone("Asia/Kolkata")
    current_time = datetime.datetime.now(ist)
    return current_time.strftime("%H:%M:%S")

def chat_tool(user_input):
    prompt = f"""
You are a helpful AI assistant.
Answer clearly in simple language.

User: {user_input}
Assistant:
"""
    return llm(prompt)[0]["generated_text"].strip()

def decide_and_act(user_input):
    if re.search(r"[0-9].*[\+\-\*/]", user_input):
        return calculator_tool(user_input)
    if "time" in user_input.lower():
        return time_tool()
    return chat_tool(user_input)

print("Multi-Tool AI Assistant (type 'exit' to quit)")

while True:
    user_input = input("You: ")
    if user_input.lower() == "exit":
        print("Agent: Goodbye!")
        break
    print("Agent:", decide_and_act(user_input))
