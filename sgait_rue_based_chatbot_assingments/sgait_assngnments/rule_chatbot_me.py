import nltk
nltk.download('punkt')
nltk.download('stopwords')
from nltk.chat.util import Chat, reflections
# Define patterns and responses
pairs = [
   [r"hi|hello|hey", ["Hello! How can I help you today?", "Hi there! How may I assist you?"]],
   [r"help me|i need (.*)|(.*) for me ",["okay pls tell me your prolem"]],
   [r"(.*) help (.*)",["describe me what do you need"]],
   [r"I need help with my account.",["Please choose one option: /n 1.Reset password /n 2.Update email /n 3.Delete account"]],
    [r"What are your business hours?",["Our support team is available 9 AM – 6 PM, Monday to Friday."]],
   [r"my name is (.*)", ["Hello %1! How can I assist you today?"]],
   [r"(.*) your name?", ["I am your friendly chatbot!"]],
   [r"bye|exit", ["Goodbye! Have a great day!", "See you later!"]],
   [r"(.*)", ["I'm sorry, I didn't understand that. Could you rephrase?"]]
]
# Create chatbot class
class SimpleChatbot:
   def __init__(self, pairs):
       self.chat = Chat(pairs, reflections)
   def respond(self, user_input):
       return self.chat.respond(user_input)
# Initialize and interact with the chatbot
chatbot = SimpleChatbot(pairs)
while True:
   user_input = input("You: ")
   if user_input.lower() == "exit":
       print("Chatbot: Goodbye!")
       break
   print(f"Chatbot: {chatbot.respond(user_input)}")
