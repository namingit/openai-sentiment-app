import os
import json

from openai import OpenAI
from dotenv import load_dotenv


# Load environment variables
load_dotenv()

# Initialize OpenAI client
client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY")
)


def analyze_sentiment(sentence):

    """
    Analyze sentiment using OpenAI API
    """

    # Create prompt
    prompt = f"""
    Analyze the sentiment of the following sentence.

    Sentence:
    "{sentence}"

    Return ONLY valid JSON in this format:

    {{
        "sentiment": "Positive/Negative/Neutral",
        "confidence_score": 0-100,
        "reason": "short explanation"
    }}
    """

    # Call OpenAI API
    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[
            {
                "role": "system",
                "content": "You are a sentiment analysis assistant."
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0
    )

    # Extract response text
    result_text = response.choices[0].message.content

    # Convert JSON string to Python dictionary
    result_json = json.loads(result_text)

    return result_json