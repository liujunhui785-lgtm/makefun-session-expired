# Your Session Has Expired: The One-Line Version That Hurts
# make.fun entry: prints the one-line entry to stdout and writes entry.txt
ENTRY = 'Please log in again—your session expired, taking your unsaved form, your place in line, and the password you swore was right with it.'

if __name__ == "__main__":
    print(ENTRY)
    with open("entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
