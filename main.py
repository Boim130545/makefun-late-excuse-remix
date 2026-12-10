import os

def main():
    excuse = "My neighbor Gary trapped me in the driveway for 40 minutes to debate the copyright infringement of my lawnmower."
    os.makedirs("output", exist_ok=True)
    with open("output/entry.txt", "w", encoding="utf-8") as f:
        f.write(excuse + "\n")
    print(excuse)

if __name__ == "__main__":
    main()
