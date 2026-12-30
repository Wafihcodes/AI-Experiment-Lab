
import re


def analyze_text(text: str) -> dict:
    """ Analyze text and return basic statistics."""

    words = text.split()
    sentences = re.split(r"[.!?]+", text)
    sentence_count = sum(1 for sentence in sentences if sentence.strip())

    return {
        "words": len(words),
        "characters": len(text),
        "sentences": sentence_count
    }


def main():
    print("=== AI Text Analyzer ===")

    user_text = input("\nEnter your text: ")

    if not user_text.strip():
        print("Please enter some text to analyze.")
        return

    results = analyze_text(user_text)

    print("\n=== Analysis Results ===")
    print(f"Word count: {results['words']}")
    print(f"Character count: {results['characters']}")
    print(f"Sentence count: {results['sentences']}")


if __name__ == "__main__":
    main()

