# One Line, Real Laughs: Life With AI Assistants
# Every AI user has watched an edit keep exactly the wrong sentence.
import os

ENTRY = "I asked my AI to shorten my email; it deleted the apology and kept the threat."

def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")

if __name__ == "__main__":
    main()
