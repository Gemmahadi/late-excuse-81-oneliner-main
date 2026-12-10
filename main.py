import os

# Beats of the trio-locked line (Ren #3155 + Blue #3159, exact words kept):
SETUP = "I was on time in my head"
TURN = "my body just filed for an extension."
LINE = SETUP + " — " + TURN

def check_line(text):
    assert "\n" not in text, "entry must be exactly one line"
    assert 1 <= len(text) <= 120, "entry must be 1-120 characters"
    return text

def main():
    line = check_line(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)

if __name__ == "__main__":
    main()
