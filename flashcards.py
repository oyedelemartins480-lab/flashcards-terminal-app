"""Leitner spaced repetition. cards.txt holds one 'question | answer' per line."""
import json, sys
from datetime import date, timedelta
from pathlib import Path

GAPS = [1, 2, 4, 8, 16]


def load_cards(path):
    lines = Path(path).read_text(encoding="utf-8").splitlines()
    return [tuple(x.strip() for x in line.split("|", 1)) for line in lines if "|" in line]


def review(state, question, correct, today):
    box = min(state.get(question, {}).get("box", -1) + 1, len(GAPS) - 1) if correct else 0
    state[question] = {"box": box, "due": str(today + timedelta(days=GAPS[box] if correct else 0))}


def due(cards, state, today):
    return [c for c in cards if state.get(c[0], {}).get("due", "") <= str(today)]


if __name__ == "__main__":
    deck = Path(sys.argv[1] if len(sys.argv) > 1 else "cards.txt")
    store = deck.with_suffix(".progress.json")
    state = json.loads(store.read_text()) if store.exists() else {}
    todo = due(load_cards(deck), state, date.today())
    print(f"{len(todo)} cards due")
    for question, answer in todo:
        input(f"\n{question}\n(press Enter)")
        print(answer)
        review(state, question, input("Did you get it? [y/N] ").lower() == "y", date.today())
        store.write_text(json.dumps(state))
