from textblob import TextBlob

tools = {
    "hours": {
        "keywords": ['hours', 'open', 'close'],
        "response": 'We are open from 8am and close at 9pm in the evening'
    },
    "return": {
        "keywords": ['refund', 'payback', 'moneyback'],
        "response": 'Will be glad to help you with the refund process. Please let me contact the financial manager in charge!'
    },
}


def get_response(message):
    # Convert the message to lowercase for consistent matching
    message = message.lower().strip()

    for user_data in tools.values():
        for word in user_data["keywords"]:
            if word in message:
                return user_data["response"]

    # Analyzing the sentiment of the message using TextBlob
    sentiment = TextBlob(message).sentiment.polarity

    # Return response based on the sentiment score
    if sentiment > 0:
        return "That's great to hear!"
    elif sentiment < 0:
        return "I'm sorry to hear that, how can I help?"
    else:
        return "I see, elaborate more on that"


def chat():
    print("Hello! I'm not Brunoo Fernandes but how can I assist you?")

    # Read input inside the loop condition so it updates each iteration
    while (user := input("You: ").strip().lower()) not in ['exit', 'quit', 'bye']:
        print(f"\nAgent: {get_response(user)}")

    print("Thanks for reaching out, have a great day ahead!")


if __name__ == "__main__":
    chat()