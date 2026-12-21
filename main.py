import os

# A houseplant that has given up: the leaning simply stops.
# Draft note: plants lean toward light; that is their whole job.
# Stopping is quieter and sadder than any complaint.
# The light never leaning back makes it one-sided.
# No watering schedule, no scolding, just a verdict.
# The final word is the plant accepting the arrangement.
# One line, well under 160 characters.
TEXT = "I have stopped leaning toward the light; the light never once leaned toward me."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
