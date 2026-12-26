from google import genai

from app.config import (
    GEMINI_API_KEY,
    GEMINI_MODEL
)

from app.tools import (
    get_order_status,
    get_customer,
    calculate_discount
)

from app.tool_loop import run_tool_loop

from app.conversation import Conversation


client = genai.Client(api_key=GEMINI_API_KEY)


def test_tools():

    print("\n--- TOOL TESTS ---")

    print(get_order_status("ORD1001"))

    print(get_customer("CUST101"))

    print(calculate_discount(1000, 10))


def test_tool_loop():

    print("\n--- GEMINI TOOL LOOP ---")

    result = run_tool_loop(
        "Find order ORD1001 status, "
        "customer CUST101 details, and calculate "
        "10 percent discount for 1000."
    )

    print("\nFinal answer:", result)


def stateless_demo():

    print("\n--- STATELESS TEST ---")

    first = client.models.generate_content(
        model=GEMINI_MODEL,
        contents="My favorite color is blue. Reply OK."
    )

    print("First response:", first.text)

    second = client.models.generate_content(
        model=GEMINI_MODEL,
        contents="What is my favorite color?"
    )

    print("Second response:", second.text)

    print("Requests were sent independently.")


def conversation_demo():

    print("\n--- CONVERSATION MEMORY ---")

    conversation = Conversation()

    questions = [
        "Remember my project code name is BLUEBIRD-2026.",
        "What is Python?",
        "What is an API?",
        "Explain machine learning.",
        "What is FastAPI?",
        "Explain PostgreSQL.",
        "What is an LLM?",
        "Explain tokenization.",
        "What is asynchronous programming?",
        "What is JSON?",
        "What is a database?",
        "Explain cloud computing.",
        "What is an SDK?",
        "Explain REST APIs.",
        "Summarize our discussion."
    ]

    for question in questions:

        answer = conversation.chat(question)

        print("\nUser:", question)
        print("Gemini:", answer)

    conversation.summarize_old_messages()

    print("\n--- EARLY FACT TEST ---")

    answer = conversation.chat(
        "What was my project code name?"
    )

    print("Gemini:", answer)

    print("\nMemory:", conversation.show_memory())


def main():

    print("=" * 50)

    print("TASK 3 - GEMINI TOOLS AND MEMORY")

    print("=" * 50)

    test_tools()

    test_tool_loop()

    stateless_demo()

    conversation_demo()

    print("\nTASK 3 COMPLETED SUCCESSFULLY")


if __name__ == "__main__":

    main()
