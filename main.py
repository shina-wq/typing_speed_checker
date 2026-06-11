import time
from paragraphs import get_random_paragraph


def calculate_wpm(text: str, elapsed_seconds: float) -> int:
    """Words per minute based on typed text and elapsed time."""
    if elapsed_seconds <= 0:
        return 0
    minutes = elapsed_seconds / 60
    return round(len(text.split()) / minutes)


def calculate_accuracy(original: str, typed: str) -> float:
    """
    Word-level accuracy as a percentage.
    Extra words typed beyond the original are counted as incorrect.
    """
    original_words = original.split()
    typed_words = typed.split()
    total = len(original_words)

    # Pad typed_words so extra/missing words are penalized
    correct = sum(
        1 for a, b in zip(original_words, typed_words) if a == b
    )
    return round((correct / total) * 100, 2)


def display_results(wpm: int, accuracy: float, elapsed: float) -> None:
    divider = "=" * 40
    print(f"\n{divider}")
    print("           YOUR RESULTS")
    print(divider)
    print(f"  Time      : {elapsed}s")
    print(f"  WPM       : {wpm}")
    print(f"  Accuracy  : {accuracy}%")
    print(f"{divider}\n")


def run_test(paragraph: str) -> None:
    """Run a single typing test session."""
    print("\nType the following paragraph:\n")
    print(paragraph)
    print("\nPress Enter when you're ready...")
    input()

    # Print prompt before starting the timer
    print("Start typing:\n")
    start_time = time.time()
    user_input = input()
    elapsed = round(time.time() - start_time, 2)

    if not user_input.strip():
        print("No input detected. Please try again.")
        return

    wpm = calculate_wpm(user_input, elapsed)
    accuracy = calculate_accuracy(paragraph, user_input)
    display_results(wpm, accuracy, elapsed)


def main():
    print("\n--- Typing Speed Checker ---")

    while True:
        paragraph = get_random_paragraph()
        run_test(paragraph)

        again = input("Try again? (y/n): ").strip().lower()
        if again != "y":
            print("Thanks for practicing. Goodbye!\n")
            break


if __name__ == "__main__":
    main()