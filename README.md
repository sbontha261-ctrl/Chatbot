# Simple Q&A Chatbot

This project is a **terminal-based Q&A chatbot** implemented using Python and ChatterBot.  
The chatbot can answer basic questions based on a small dataset and allows users to interact in real-time.

## Features
- Class-based chatbot design
- Conversation data stored in a JSON file (`training_data.json`)
- Interactive terminal interface
- Easy to extend with more Q&A pairs

## Requirements
- Python 3.10
- ChatterBot 1.2.2
- ChatterBot-Corpus 1.2.0
- spaCy 3.8.3
- numpy 1.25.2

## Installation
1. Create and activate a virtual environment (Python 3.10 recommended):
    ```bash
    py -3.10 -m venv venv
    venv\Scripts\activate
    ```
2. Install dependencies:
    ```bash
    pip install -r requirements.txt
    ```
3. Download spaCy English model:
    ```bash
    python -m spacy download en_core_web_sm
    ```

## Usage
Run the chatbot:
```bash
python chatbot.py
