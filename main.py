"""
main.py - Full pipeline: train then predict
Run: python main.py
"""

from train   import load_data, train_and_evaluate, save_artifacts
from predict import load_artifacts, predict, print_result, DEMO_EMAILS


def main():
    print("=" * 55)
    print("  SPAM EMAIL CLASSIFIER")
    print("=" * 55)

    # ── 1. Train ──────────────────────────────
    print("\n[1/3] Loading & training model...\n")
    df = load_data()
    model, vectorizer = train_and_evaluate(df)
    save_artifacts(model, vectorizer)

    # ── 2. Demo predictions ───────────────────
    print("\n" + "=" * 55)
    print("[2/3] Running demo predictions...")
    print("=" * 55)

    model, vectorizer = load_artifacts()
    for email in DEMO_EMAILS:
        print(f'\n📧 "{email[:65]}{"..." if len(email) > 65 else ""}"')
        result = predict(email, model, vectorizer)
        print_result(result)

    # ── 3. Interactive mode ───────────────────
    print("\n" + "=" * 55)
    print("[3/3] Try it yourself!")
    print("=" * 55)
    print("Type an email and press Enter (or 'q' to quit):\n")

    while True:
        try:
            user_input = input("📧  Email: ").strip()
            if user_input.lower() in ("q", "quit", "exit", ""):
                print("\nGoodbye!")
                break
            result = predict(user_input, model, vectorizer)
            print_result(result)
            print()
        except (KeyboardInterrupt, EOFError):
            print("\nGoodbye!")
            break


if __name__ == "__main__":
    main()
