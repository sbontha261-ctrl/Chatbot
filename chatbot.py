"""
Simple Q&A Chatbot
Class-based design using ChatterBot and JSON training
"""

import json
from chatterbot import ChatBot
from chatterbot.trainers import ListTrainer
import spacy

# Ensure spaCy English model is loaded
try:
    spacy.load("en_core_web_sm")
except OSError:
    from spacy.cli import download
    download("en_core_web_sm")

class QnAChatbot:
    """Class for creating and interacting with a simple Q&A chatbot."""
    
    def __init__(self, name="ClassBot"):
        # Create chatbot instance
        self.bot = ChatBot(
            name,
            storage_adapter="chatterbot.storage.SQLStorageAdapter",
            logic_adapters=["chatterbot.logic.BestMatch"],
            database_uri="sqlite:///classbot_db.sqlite3"
        )
        self.trainer = ListTrainer(self.bot)
    
    def load_training_data(self, file_path):
        """Load Q&A pairs from JSON file and train the bot."""
        try:
            with open(file_path, "r") as f:
                data = json.load(f)
            conversations = []
            for item in data["conversations"]:
                conversations.append(item["question"])
                conversations.append(item["answer"])
            self.trainer.train(conversations)
            print("Training completed successfully!")
        except Exception as e:
            print("Error loading training data:", e)
    
    def chat(self):
        """Start the interactive terminal chat."""
        print("\nChatbot ready! Type something to begin (type 'quit' to exit)...\n")
        while True:
            user_input = input("You: ")
            if user_input.lower() in ["quit", "exit"]:
                print("Bot: Goodbye!")
                break
            response = self.bot.get_response(user_input)
            print("Bot:", response)

# Main execution
if __name__ == "__main__":
    chatbot = QnAChatbot()
    chatbot.load_training_data("training_data.json")
    chatbot.chat()
