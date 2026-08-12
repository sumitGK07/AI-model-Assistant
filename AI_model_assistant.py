import os
from pathlib import Path
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_mistralai import ChatMistralAI


# --------------------------------------------------
# Load API keys
# --------------------------------------------------

load_dotenv(Path(__file__).resolve().parent / ".env")

groq_key = os.getenv("GROQ_API_KEY")
mistral_key = os.getenv("MISTRAL_API_KEY")


# --------------------------------------------------
# Display title
# --------------------------------------------------

print("=" * 60)
print("             MULTI-MODEL AI ASSISTANT")
print("=" * 60)


# --------------------------------------------------
# Select model
# --------------------------------------------------

print("\nChoose a model:")
print("1. Groq - Llama 3.1 8B Instant")
print("2. Mistral - Mistral Small 2603")

choice = input("\nEnter 1 or 2: ").strip()


# --------------------------------------------------
# Initialize selected model
# --------------------------------------------------

if choice == "1":

    if not groq_key:
        print("\nError: GROQ_API_KEY is missing.")
        print("Please add it to your .env file.")
        exit()

    try:

        llm = ChatGroq(
            model="llama-3.1-8b-instant",
            groq_api_key=groq_key
        )

        model_name = "Groq - Llama 3.1 8B Instant"

    except Exception as e:

        print("\nCould not initialize Groq.")
        print("Error:", e)
        exit()


elif choice == "2":

    if not mistral_key:
        print("\nError: MISTRAL_API_KEY is missing.")
        print("Please add it to your .env file.")
        exit()

    try:

        llm = ChatMistralAI(
            model="mistral-small-2603",
            mistral_api_key=mistral_key
        )

        model_name = "Mistral - Mistral Small 2603"

    except Exception as e:

        print("\nCould not initialize Mistral.")
        print("Error:", e)
        exit()


else:

    print("\nInvalid choice.")
    print("Please run the program again and choose 1 or 2.")
    exit()


# --------------------------------------------------
# Start assistant
# --------------------------------------------------

print("\n" + "=" * 60)
print(f"Selected Model: {model_name}")
print("Type 'quit' to exit.")
print("=" * 60)


while True:

    question = input("\nYou: ").strip()

    if question.lower() == "quit":
        print("\nThank you for using the Multi-Model Assistant!")
        break

    if not question:
        print("Please enter a question.")
        continue

    try:

        response = llm.invoke(question)

        print("\nAI:")
        print(response.content)

    except Exception as e:

        print("\nModel request failed.")
        print("Error:", e)
        print("Please check your API key or try again.")
