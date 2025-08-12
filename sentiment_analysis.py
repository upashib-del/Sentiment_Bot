from textblob import TextBlob

# Dictionary to store learned phrases and responses
learned_responses = {}

def analyze_sentiment(text):
    blob = TextBlob(text)
    polarity = blob.sentiment.polarity

    if polarity > 0:
        sentiment = "Positive 😊"
    elif polarity < 0:
        sentiment = "Negative 😞"
    else:
        sentiment = "Neutral 😐"

    return sentiment, polarity

def save_to_log(user_text, sentiment, score):
    with open("sentiment_log.txt", "a", encoding="utf-8") as file:
        file.write(f"Input: {user_text}\nSentiment: {sentiment} (Score: {score:.2f})\n\n")

if __name__ == "__main__":
    print("Sentiment Analysis Tool with Learning (type 'exit' to quit)")
    print("You can teach me new phrases: learn question:answer\n")

    while True:
        user_input = input("Enter sentence(s): ").strip()
        
        # Exit condition
        if user_input.lower() == "exit":
            print("Goodbye!")
            break

        # Learning new phrase-response
        if user_input.lower().startswith("learn "):
            try:
                # Extract question and answer
                learn_text = user_input[6:]
                question, answer = learn_text.split(":", 1)
                learned_responses[question.strip().lower()] = answer.strip()
                print(f"Got it! I learned that '{question.strip()}' means '{answer.strip()}'.\n")
            except ValueError:
                print("Please use the format: learn question:answer\n")
            continue

        # Check if user input matches learned phrases
        found = False
        for phrase in learned_responses:
            if phrase in user_input.lower():
                print(f"Learned response: {learned_responses[phrase]}\n")
                found = True
                break

        if found:
            # Still save input and sentiment even if learned response used
            sentiment, score = analyze_sentiment(user_input)
            save_to_log(user_input, sentiment, score)
            continue

        # Normal sentiment analysis
        sentiment, score = analyze_sentiment(user_input)
        print(f"Sentiment: {sentiment} (Score: {score:.2f})\n")

        # Save input and sentiment to file
        save_to_log(user_input, sentiment, score)
