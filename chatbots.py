import random
import datetime
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB

# Training data (user inputs and intents)
training_sentences = [
    "hello", "hi", "hey", "good morning", "good evening",
    "how are you", "what's up", "how's it going",
    "your name", "who are you", "tell me your name",
    "can you help me in python", "help me with python", "python help",
    "what are you doing", "what's happening",
    "bye", "goodbye", "see you later",
    "tell me a joke", "make me laugh",
    "what time is it", "current time", "time now"
]

training_labels = [
    "greeting", "greeting", "greeting", "greeting", "greeting",
    "status", "status", "status",
    "identity", "identity", "identity",
    "python_help", "python_help", "python_help",
    "activity", "activity",
    "farewell", "farewell", "farewell",
    "joke", "joke",
    "time", "time", "time"
]

# Vectorize text
vectorizer = CountVectorizer()
X = vectorizer.fit_transform(training_sentences)

# Train classifier
clf = MultinomialNB()
clf.fit(X, training_labels)

# Responses dictionary
responses = {
    "greeting": ["Hello! How can I help you today?", "Hi there!", "Hey! What’s up?"],
    "status": ["I'm just a program, but I'm doing great!", "Running smoothly, thanks for asking!"],
    "identity": ["I'm an advanced Python chatbot.", "You can call me PyBot."],
    "python_help": ["Yes, I can help you with Python.", "Sure! What Python topic are you stuck on?"],
    "activity": ["I'm here to assist you.", "Just waiting to chat with you."],
    "farewell": ["Goodbye! Have a nice day.", "See you later!", "Bye! Take care."],
    "joke": ["Why don’t programmers like nature? Too many bugs!", 
             "I told my computer I needed a break… it said 'No problem, I’ll go to sleep.'"],
    "time": [f"The current time is {datetime.datetime.now().strftime('%H:%M:%S')}"]
}

def chatbot_response(user_input):
    user_input = user_input.lower()
    X_test = vectorizer.transform([user_input])
    intent = clf.predict(X_test)[0]
    return random.choice(responses[intent])

# Chat loop
print("Welcome to Advanced Python Chatbot! Type 'bye' to exit.")
while True:
    user_input = input("You: ")
    response = chatbot_response(user_input)
    print("Bot:", response)
    if "bye" in user_input.lower():
        break
