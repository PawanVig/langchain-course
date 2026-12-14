from dotenv import load_dotenv
import os

def main():
    load_dotenv()
    openai_api_key = os.getenv("OPENAI_API_KEY")
    print(openai_api_key)
    print("Hello from langchain-course!")


if __name__ == "__main__":
    main()
