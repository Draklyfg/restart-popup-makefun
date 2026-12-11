import os

ENTRY = "Restart required to install updates: I watched all 6 pitch rehearsals, waited for your CEO to join, then on slide 23 of 24 I rebooted to move the volume icon 4 pixels left."

def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
