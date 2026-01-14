from dotenv import load_dotenv
import os

load_dotenv()  # 👈 MUST be first


from agent.graph import agent_response

state = {
    "history": [],
    "intent": None,
    "name": None,
    "email": None,
    "platform": None,
    "awaiting": None
}

print("🤖 AutoStream Agent (type 'exit' to quit)\n")

while True:
    user_input = input("User: ").strip()

    # 🚪 Global quit
    if user_input.lower() in ["exit", "quit", "q"]:
        print("Agent: 👋 Goodbye! Have a great day.")
        break

    if not user_input:
        print("Agent: Please enter a valid response.")
        continue

    response = agent_response(state, user_input)
    print("Agent:", response)

