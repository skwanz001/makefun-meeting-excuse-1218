import os

# Why this line: it opens with a plain apology a real employee would
# actually say, then admits the embarrassing truth instead of inventing
# a disaster. The concrete image is rehearsing the update on a cat at
# home, which quietly proves the meeting was forgotten, and the turn
# lands in the last few words: the cat was not a rehearsal audience,
# it was the whole audience. No traffic, no alarm clock, no calendar
# cliché, and it reads aloud in one breath at 17 words.
LINE = (
    "Sorry, I practiced my whole update on my cat, "
    "who turned out to be my entire audience."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
