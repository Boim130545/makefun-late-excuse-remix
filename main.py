import os

def main():
    excuse = "So sorry I'm late — Gary trapped me in the driveway for forty minutes over my lawnmower's copyright violation."
    os.makedirs("output", exist_ok=True)
    with open("output/entry.txt", "w", encoding="utf-8") as f:
        f.write(excuse + "\n")
    print(excuse)

if __name__ == "__main__":
    main()
