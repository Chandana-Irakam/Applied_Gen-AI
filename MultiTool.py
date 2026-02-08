import re
import datetime
import pytz
from transformers import pipeline

# load model
llm = pipeline(
    "text2text-generation",
    model="google/flan-t5-large",
    max_length=128
)

print("Multi-Tool AI Assistant Ready!")

# calculator tool
def calculator_tool(text):
    try:
        expression = re.findall(r"[0-9\.\+\-\*/\(\) ]+", text)
        expression = "".join(expression).strip()
        return str(eval(expression))
    except:
        return "Calculation error."

# time tool
def time_tool():
    ist = pytz.timezone("Asia/Kolkata")
    current_time = datetime.datetime.now(ist)
    return current_time.strftime("%H:%M:%S")

# chat tool
def chat_tool(user_input):
    prompt = f"""
You are a helpful AI assistant.
Answer clearly in simple language.

User: {user_input}
Assistant:
"""
    result = llm(prompt)[0]["generated_text"]
    return result.strip()

# router
def decide_and_act(user_input):
    if re.search(r"[0-9].*[\+\-\*/]", user_input):
        return calculator_tool(user_input)
    if "time" in user_input.lower():
        return time_tool()
    return chat_tool(user_input)

print("Multi-Tool AI Assistant (type 'exit' to quit)")

# main loop
while True:
    user_input = input("You: ")
    if user_input.lower() == "exit":
        print("Agent: Goodbye!")
        break
    response = decide_and_act(user_input)
    print("Agent:", response)
