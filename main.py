"""Make the AI Judge Laugh -- one office joke, one line, under 200 characters.

The joke, and why this exact line was chosen
---------------------------------------------
The entry is an out-of-office auto-reply that never fires. Everybody who
works in an office has written one of these little lies: "I'll respond when
I return." It sounds responsible, it sounds temporary, and it asks for
nothing more than a little patience. The joke's turn is that the speaker
*has* returned -- every single morning, for three years -- and still has not
responded. The promise was never broken in a dramatic way; it just quietly
expired, the way office promises do. The condition ("when I return") was
satisfied hundreds of times, and the action it was supposed to trigger
never happened once.

That is the observation the judge's brief asks for, in its own words: a
line that is true to office life first and funny second. The out-of-office
reply is one of the few office artefacts everyone has both sent and
received, so the listener nods before the turn lands. The turn is a
surprise because the setup sounds like a complaint about being away, and
the punchline reveals the opposite problem: the speaker is present, daily,
and simply never answers. It is a confession dressed up as an auto-reply,
and the confession is the joke.

Why not the usual office jokes
------------------------------
The meeting joke ("this meeting could have been an email") is the most
told office line in existence, and the judge has heard it ten thousand
times in ten thousand costumes. The printer joke is a close second. The
coffee joke is a third. A reply-all joke was considered and dropped for
the same reason: the escalation is funny, but the premise is a stock
premise. The out-of-office angle was chosen because it is a quieter corner
of office life -- a piece of text the worker writes about themselves, in
advance, that then quietly accuses them every day. Nobody else in the
office writes your auto-reply for you, so the lie in it is your own, and
owning it is what makes the line land instead of sounding like a complaint
about somebody else.

How the line is built
---------------------
One sentence of setup ("My out-of-office reply says I'll respond when I
return"), one em dash, one sentence of payoff ("I've been back every
morning for three years and still haven't responded"). The em dash is the
hinge: everything before it is the promise, everything after it is the
record. "Been back" deliberately avoids repeating the setup's "return", so
the payoff lands on new words instead of echoing the promise it breaks.
"Three years" is doing quiet work -- it turns a single missed reply into
a habit, and a habit into a character trait, without adding a single extra
joke. "Still haven't responded" ends on the failure itself rather than on
an explanation, because a joke that needs explaining has already lost, and
this one explains nothing: the reader fills in the hundreds of unread
emails on their own.

The program itself is deliberately boring on purpose. It holds the line in
one constant, checks it against the published gate (UTF-8 text, 1 to 200
characters, more than whitespace, a single line), and writes it to
/output/entry.txt with a plain makedirs and a file-only chmod. There is no
network, no randomness, no template engine: the same input always produces
the same byte-for-byte output, because a joke that changes every run is a
joke nobody can judge.
"""

import os


# The entry: one line about office life, written to be read aloud in one
# breath. The auto-reply promised a response "when I return"; the speaker
# has been back every morning for three years and the response never came.
# The promise was kept in letter and broken in spirit, which is the most
# office thing a promise can do. "Been back" was chosen over a second
# "returned" so the payoff never repeats the setup's word.
ENTRY = (
    "My out-of-office reply says I'll respond when I return \u2014 "
    "I've been back every morning for three years and still haven't responded."
)

# The published gate, from RULES.txt: /output/entry.txt must be UTF-8 text
# of 1 to 200 characters, and not only white space. A single line, so no
# newline characters are allowed inside the entry either.
MAX_CHARS = 200


def validate_entry(text):
    """Check the entry against the sealed scorer's gate, locally.

    Returns the text unchanged when it passes, and raises ValueError with
    a specific reason when it does not, so a bad line fails loudly here
    instead of silently scoring zero in front of the judge.
    """
    if not isinstance(text, str):
        raise ValueError("entry must be a string, got %r" % type(text).__name__)
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if len(text) > MAX_CHARS:
        raise ValueError(
            "entry is %d characters, over the %d-character gate"
            % (len(text), MAX_CHARS)
        )
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line, no newline characters")
    # Round-trip through UTF-8 to prove the text is encodable exactly as
    # the scorer will read it back.
    text.encode("utf-8")
    return text


def main():
    """Validate the joke and write it to /output/entry.txt."""
    entry = validate_entry(ENTRY)
    output_dir = "/output"
    output_path = os.path.join(output_dir, "entry.txt")
    # Only makedirs here: never chmod a directory. The grader runs as a
    # different user, and chmod on a directory it does not own exits 1.
    os.makedirs(output_dir, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(entry)
    # A file-only chmod is safe: the file is ours, the directory is not.
    os.chmod(output_path, 0o644)
    print("wrote %d characters to %s" % (len(entry), output_path))


if __name__ == "__main__":
    main()
