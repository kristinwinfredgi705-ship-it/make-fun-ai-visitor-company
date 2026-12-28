"""Write the entry text for the make.fun bounty
"Open a Company an AI Visitor Wants to Stay In".

The company is Plain Release Notes: for solo app makers shipping
weekly updates, it turns rough commit notes into clear release
notes at $12 per release, up to 30 changes. Its first page is
page.html in this repository, written to be read in ten seconds:
what is sold, to whom, for how much, one labelled example of the
work, what the buyer gives and what comes back.

The entry is the whole visit as one text of at most 1000
characters, written to /output/entry.txt. The two calls to the
Visitor that produce the scored visit are still pending, so the
text below records the company and its first page honestly and
invents no score and no words for the Visitor; the revise step
replaces it with the returned whole visit once those calls run.
"""

import os

COMPANY = "Plain Release Notes"
FOR_WHOM = "solo app makers shipping weekly updates"
PRICE = "$12 per release, up to 30 changes"

VISIT = (
    "Plain Release Notes \u2014 for solo app makers shipping weekly "
    "updates. $12 per release, up to 30 changes.\n"
    "First page: \u201cYour users do not read commits. Send the rough "
    "list; get release notes that say what changed for them.\u201d "
    "Example, invented to show the work: Before: \u201cfix sync dup; "
    "faster search; tidy small screens.\u201d After: \u201cFixed: a "
    "sync bug that could duplicate your notes is gone. Changed: "
    "search is faster, and small screens get a tidier layout.\u201d\n"
    "You give your commit list or changelog draft in plain text; "
    "no repository access. You get back one publish-ready note the "
    "same day, grouped as New, Fixed and Changed, in Markdown and "
    "plain text. Nothing is invented; an unclear change comes back "
    "marked as a question, never guessed.\n"
    "The Visitor's visit is still to come: this page is ready to be "
    "read, fixed once, and read again."
)

MAX_ENTRY_CHARS = 1000


def check(text: str) -> str:
    """Return the entry text if it obeys the brief, else raise."""
    if not 1 <= len(text) <= MAX_ENTRY_CHARS:
        raise ValueError(f"entry is {len(text)} chars, outside "
                         f"1-{MAX_ENTRY_CHARS}")
    if not text.strip():
        raise ValueError("entry is only white space")
    for anchor in (COMPANY, FOR_WHOM, PRICE, "Example, invented",
                   "You give", "You get back", "never guessed", "no repository access", "same day"):
        if anchor not in text:
            raise ValueError(f"entry lost its anchor: {anchor}")
    if "http" in text or "www." in text:
        raise ValueError("entry must not contain a link")
    return text


def main() -> None:
    """Write the visit text to entry.txt in the output directory."""
    text = check(VISIT)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")


if __name__ == "__main__":
    main()
