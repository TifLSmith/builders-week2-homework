"""Week 2 homework: fix the date extractor.

Our event bot reads show notices and puts the EVENT date on the calendar.
Right now it grabs the first date it sees, which is often the RSVP deadline.

Your job: change extract_event_date() so it returns the date of the event itself.
Only edit this file. Run the tests with:  python -m unittest -v
"""

import re
from datetime import datetime

NOTICE = (
    "BK UNDERGROUND SESSIONS #12: Presale RSVP lottery drops October 14, 2026 at 6:00 PM online. "
    "Secret warehouse doors open October 21, 2026 at 11:00 PM for the live set. "
    "Curfew strictly midnight. 21+ only."
)

DATE_PATTERN = r"(January|February|March|April|May|June|July|August|September|October|November|December) (\d{1,2}), (\d{4})"


def to_iso(match):
    """Turn a regex match like 'October 21, 2026' into '2026-10-21'."""
    return datetime.strptime(match.group(0), "%B %d, %Y").strftime("%Y-%m-%d")


# Words that mark a date as a deadline or sale date, not the event itself.
DEADLINE_WORDS = re.compile(
    r"\b(rsvp|presale|pre-sale|lottery|by|closes?|deadline|due|register|registration|"
    r"sign[- ]?up|tickets? (?:go )?on sale|on sale|until|no later than)\b",
    re.IGNORECASE,
)


def extract_event_date(text):
    """Return the event date as 'YYYY-MM-DD', or None if the notice has no event date.

    Each date is judged by the words just before it in its own sentence: if
    those words say RSVP, presale, by, closes, deadline, etc., the date is a
    deadline and is skipped. The first date that isn't a deadline is the event.
    """
    for match in re.finditer(DATE_PATTERN, text):
        # Look back from the date to the start of its sentence.
        sentence_start = max(text.rfind(". ", 0, match.start()), text.rfind("\n", 0, match.start())) + 1
        lead_in = text[sentence_start:match.start()]
        if not DEADLINE_WORDS.search(lead_in):
            return to_iso(match)
    return None


if __name__ == "__main__":
    print("Event date:", extract_event_date(NOTICE))
