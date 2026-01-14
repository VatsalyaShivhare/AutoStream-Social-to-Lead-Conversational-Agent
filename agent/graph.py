from llm.intent_router import detect_intent
from llm.rag import load_retriever
from tools.lead_capture import mock_lead_capture

retriever = load_retriever()

def agent_response(state, user_input):

    # Detect intent (do not override active lead flow)
    if not state["intent"] or state["intent"] != "high_intent":
        state["intent"] = detect_intent(user_input)

    intent = state["intent"]

    # 1️⃣ Greeting
    # 🙏 Thank-you response
    if intent == "thanks":
     return "You're very welcome 😊 If you need anything else, just let me know!"

    if intent == "greeting":
        return "Hi 👋 How can I help you with AutoStream today?"

    # 2️⃣ Product Inquiry (RAG)
    if intent == "product_inquiry":
        docs = retriever.invoke(user_input)
        return docs[0].page_content

    # 3️⃣ High Intent Flow
    if intent == "high_intent":

        # 🚪 Cancel lead flow
        if user_input.lower() in ["exit", "quit", "q"]:
            state["intent"] = None
            state["awaiting"] = None
            return "No problem 👍 I've cancelled the signup process."

        if not state["awaiting"]:
            state["awaiting"] = "name"
            return "Awesome! What's your name?"

        if state["awaiting"] == "name":
            if not user_input.strip():
                return "Please tell me your name 🙂"
            state["name"] = user_input.strip()
            state["awaiting"] = "email"
            return "Thanks! Could you share your email?"

        if state["awaiting"] == "email":
            if "@" not in user_input or "." not in user_input:
                return "That doesn't look like a valid email. Please try again."
            state["email"] = user_input.strip()
            state["awaiting"] = "platform"
            return "Which platform do you create content on?"

        if state["awaiting"] == "platform":
            if not user_input.strip():
                return "Please tell me which platform you use (YouTube, Instagram, etc.)."

            state["platform"] = user_input.strip()

            # ✅ SAFE TOOL CALL
            mock_lead_capture(
                state["name"],
                state["email"],
                state["platform"]
            )

            # 🔄 Reset state after success
            state["intent"] = None
            state["name"] = None
            state["email"] = None
            state["platform"] = None
            state["awaiting"] = None

            return (
                "🎉 You're all set! Our team will contact you shortly. "
                "If you need anything else, feel free to ask!"
            )
