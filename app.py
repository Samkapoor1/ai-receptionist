
# AI Receptionist
# First prototype: Business FAQ assistant

BUSINESS_NAME = "Your Business"

FAQS = {
    "hours": "We are open Monday to Friday, 9 AM to 6 PM.",
    "location": "Please contact us for our business address.",
    "services": "We offer consultations, appointments and customer support.",
    "booking": "I can help you request an appointment.",
    "price": "Please contact our team for pricing information."
}


def receptionist(question):
    question = question.lower()

    if any(word in question for word in ["hello", "hi", "hey"]):
        return f"Hello! Welcome to {BUSINESS_NAME}. How can I help you?"

    if "hour" in question or "open" in question or "close" in question:
        return FAQS["hours"]

    if "where" in question or "location" in question or "address" in question:
        return FAQS["location"]

    if "service" in question or "offer" in question:
        return FAQS["services"]

    if "book" in question or "appointment" in question:
        return FAQS["booking"]

    if "price" in question or "cost" in question:
        return FAQS["price"]

    return "I'm sorry, I don't have that information. Would you like me to connect you with a team member?"


def main():
    print(f"Welcome to {BUSINESS_NAME}'s AI Receptionist!")
    print("Type 'exit' to end the conversation.")

    while True:
        question = input("\nCustomer: ")

        if question.lower() == "exit":
            print("Receptionist: Thank you for contacting us!")
            break

        answer = receptionist(question)
        print("Receptionist:", answer)


if __name__ == "__main__":
    main()
