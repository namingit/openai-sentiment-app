from analyzer.sentiment import analyze_sentiment
from utils.validator import validate_input


def main():

    print("===================================")
    print(" OPENAI SENTIMENT ANALYZER ")
    print("===================================")

    # Get user input
    sentence = input("\nEnter your sentence: ")

    # Validate input
    if not validate_input(sentence):
        print("\nInvalid input.")
        return

    try:

        # Analyze sentiment
        result = analyze_sentiment(sentence)

        print("\n===== ANALYSIS RESULT =====")

        print(f"Sentiment        : {result['sentiment']}")
        print(f"Confidence Score : {result['confidence_score']}")
        print(f"Reason           : {result['reason']}")

    except Exception as error:
        print("\nError occurred:")
        print(error)


if __name__ == "__main__":
    main()