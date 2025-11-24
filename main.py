"""Main LLM application using Gemini API."""
from google import genai
from config import MODEL_NAME


def initialize_client():
    """Initialize the Gemini client."""
    # The client gets the API key from the environment variable `GEMINI_API_KEY`.
    client = genai.Client()
    return client


def chat_with_gemini(user_input: str, client) -> str:
    """
    Send a message to Gemini and get a response.
    
    Args:
        user_input: The user's message
        client: The initialized Gemini client
        
    Returns:
        The model's response text
    """
    response = client.models.generate_content(
        model=MODEL_NAME, 
        contents=user_input
    )
    return response.text


def main():
    """Main function to run the LLM chatbot."""
    print("🤖 Welcome to the Gemini LLM Chatbot!")
    print("Type 'exit' to quit.\n")
    
    try:
        client = initialize_client()
        print("✅ Connected to Gemini API\n")
    except Exception as e:
        print(f"❌ Error connecting to Gemini API: {e}")
        return
    
    while True:
        try:
            user_input = input("You: ").strip()
            
            if user_input.lower() == "exit":
                print("Goodbye! 👋")
                break
            
            if not user_input:
                print("Please enter a message.\n")
                continue
            
            print("Thinking...\n")
            response = chat_with_gemini(user_input, client)
            print(f"Gemini: {response}\n")
            
        except KeyboardInterrupt:
            print("\nGoodbye! 👋")
            break
        except Exception as e:
            print(f"❌ Error: {e}\n")


if __name__ == "__main__":
    main()
