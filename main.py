# One Word for Monday — make.fun entry
# Competition: u-jackxyz72-one-word-for-monday-b652034d
#
# The word: "Dawn"
# Monday, renamed. Dawn is a name first — a given name, one syllable,
# bright rather than gloomy — and it drops straight into any sentence
# where Monday would go: "See you on Dawn."

WORD = "Dawn"


def entry_word() -> str:
    # The sealed gate accepts UTF-8 text of 1-20 characters, not only
    # whitespace; the judge brief wants a single word with no spaces.
    # Guard the invariant here so a future edit can never silently
    # turn this into a phrase or an empty file.
    word = WORD.strip()
    assert word, "entry must not be empty"
    assert " " not in word, "entry must be a single word"
    assert 1 <= len(word) <= 20, "entry must be 1-20 characters"
    return word


def main() -> None:
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry_word())


if __name__ == "__main__":
    main()
