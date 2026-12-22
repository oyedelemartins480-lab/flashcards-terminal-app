from datetime import date
from flashcards import due, review


def test_boxes():
    state, today = {}, date(2027, 1, 1)
    review(state, "q", True, today)
    assert due([("q", "a")], state, today) == []
    review(state, "q", False, today)
    assert due([("q", "a")], state, today) == [("q", "a")]
