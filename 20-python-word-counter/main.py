PUNCTUATION = ".,;:!?\"'()-"


def count_words(file_name):
    try:
        file = open(file_name, "r", encoding="utf-8", errors="ignore")
    except OSError:
        return None

    counts = {}
    for line in file:
        for word in line.split():
            word = word.lower().strip(PUNCTUATION)
            if word == "":
                continue
            if word in counts:
                counts[word] = counts[word] + 1
            else:
                counts[word] = 1
    file.close()
    return counts


def show_top(counts, how_many):
    remaining = counts.copy()
    for rank in range(1, how_many + 1):
        if len(remaining) == 0:
            break
        top_word = ""
        top_count = 0
        for word in remaining:
            if remaining[word] > top_count:
                top_word = word
                top_count = remaining[word]
        print(str(rank) + ". " + top_word.ljust(12) + str(top_count))
        del remaining[top_word]


file_name = input("Enter file name (for example sample.txt): ").strip()
counts = count_words(file_name)

if counts is None:
    print("Error: could not open", file_name)
elif len(counts) == 0:
    print("The file has no words.")
else:
    total = 0
    for word in counts:
        total = total + counts[word]

    print()
    print("Total words :", total)
    print("Unique words:", len(counts))
    print()
    print("Top 5 words:")
    show_top(counts, 5)
