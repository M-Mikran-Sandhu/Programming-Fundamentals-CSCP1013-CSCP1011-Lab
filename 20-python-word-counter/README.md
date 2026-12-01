# 20 - Python Word Counter

## Objective
Read a text file, count how many times each word appears using a dictionary, and show the five most common words.

## Concepts
- Reading a text file line by line
- Dictionary as a counter: `counts[word] = counts[word] + 1`
- `lower()` and `strip()` to clean the words
- Functions that return a value, and `None` for "no result"
- `try` / `except OSError` for a file that cannot be opened
- Finding the highest value with a loop, and `del` to remove a key

## Requirements
Asks for a file name, then shows the total number of words, the number of different words and the top 5 words. Capital letters and punctuation at the ends of a word are ignored, so `Hello,` and `hello` count as the same word.

Words with the same count are shown in the order they first appear in the file.

## How to run
`sample.txt` is included. Run the program in this folder:
```
python main.py        # on some computers: python3 main.py
```

## Sample run
```
Enter file name (for example sample.txt): sample.txt

Total words : 38
Unique words: 25

Top 5 words:
1. and         4
2. a           4
3. to          3
4. python      2
5. is          2
```

File not found:
```
Enter file name (for example sample.txt): nofile.txt
Error: could not open nofile.txt
```

## What I learned
- A dictionary can count things: the word is the key and the count is the value.
- I check "word in counts" first, then add 1, or start the count at 1.
- lower() and strip() clean the word so Hello, and hello are the same word.
- A function can return None to say that something went wrong, like a missing file.
- To find the top words I find the highest count, print it, delete it with del, and repeat.
