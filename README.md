# Gemini LLM Chatbot

A simple Python project for interacting with Google's Gemini API with a clean config-based setup.

## Features

- 🤖 Interactive chatbot interface
- 🔐 Secure API key management via `.env` file
- ⚙️ Centralized configuration in `config.py`
- 🎯 Simple and easy to extend

## Project Structure

```
.
├── main.py           # Main chatbot application
├── config.py         # Configuration and API setup
├── .env              # Environment variables (API key)
├── .gitignore        # Git ignore file
├── requirements.txt  # Python dependencies
└── README.md         # This file
```

## Setup

1. **Clone or navigate to the project:**
   ```bash
   cd genai-practice
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Add your Gemini API key:**
   - Get your API key from [Google AI Studio](https://aistudio.google.com/app/apikey)
   - Update `.env` file:
     ```
     GEMINI_API_KEY=your_actual_key_here
     ```

## Usage

Run the chatbot:
```bash
python main.py
```

Then start chatting! Type `exit` to quit.

### Example:
```
🤖 Welcome to the Gemini LLM Chatbot!
Type 'exit' to quit.

✅ Connected to Gemini API

You: What is artificial intelligence?
Thinking...

Gemini: Artificial intelligence (AI) is the simulation of human intelligence...
```

## Configuration

Edit `config.py` to customize:
- `MODEL_NAME` - The Gemini model to use
- `TEMPERATURE` - Creativity level (0.0-1.0)
- `MAX_OUTPUT_TOKENS` - Maximum response length

## Requirements

- Python 3.8+
- Google Generative AI library
- python-dotenv

## Notes

- Never commit your `.env` file to version control
- Keep your API key private and secure
- Monitor your API usage on Google AI Studio dashboard
