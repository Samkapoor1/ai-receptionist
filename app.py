
from ai_provider import get_ai_provider

BUSINESS_NAME = "Your Business"

BUSINESS_CONTEXT = """
We are a small business.
We offer consultations, appointments and customer support.
Our hours are Monday to Friday, 9 AM to 6 PM.
"""

def receptionist(question):
    provider = get_ai_provider()

    return provider.generate_response(
        question,
        BUSINESS_CONTEXT
    )


def main():
    print(f"Welcome to {BUSINESS_NAME}'s Receptionist!")
    print("Type 'exit' to end.")

    while True:
        question = input("\nCustomer: ")

        if question.lower() == "exit":
            print("Thank you for contacting us!")
            break

        answer = receptionist(question)
        print("Receptionist:", answer)


if __name__ == "__main__":
    main()
