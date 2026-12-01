# 18 - Python Strings

## Objective
Read a sentence and analyse it using string functions, loops and slicing.

## Concepts
- `len()`, `split()`, `upper()`, `lower()`, `capitalize()`, `strip()`
- Looping through the letters of a string
- `in` to check a letter against "aeiou"
- Indexing with `words[0]` and `words[-1]`
- Slicing with `text[::-1]` to reverse a string
- `isalnum()` to ignore spaces and punctuation
- Palindrome check

## Requirements
Reads one sentence and shows its length, number of words, number of vowels, upper case, lower case, capitalized form, first word, last word, the reversed text, and whether it is a palindrome (capital letters, spaces and punctuation are ignored).

## How to run
```
python main.py        # on some computers: python3 main.py
```

## Sample run
```
Enter a sentence: Hello World from Python

Length      : 23 characters
Words       : 4
Vowels      : 5
Uppercase   : HELLO WORLD FROM PYTHON
Lowercase   : hello world from python
Capitalized : Hello world from python
First word  : Hello
Last word   : Python
Reversed    : nohtyP morf dlroW olleH
Palindrome  : No
```

A palindrome:
```
Enter a sentence: Madam, I'm Adam

Length      : 15 characters
Words       : 3
Vowels      : 5
Uppercase   : MADAM, I'M ADAM
Lowercase   : madam, i'm adam
Capitalized : Madam, i'm adam
First word  : Madam,
Last word   : Adam
Reversed    : madA m'I ,madaM
Palindrome  : Yes
```

An empty line:
```
Enter a sentence:
Nothing entered. Please type a sentence.
```

## What I learned
- A string is a sequence of characters, so I can loop through it and use len() on it.
- split() breaks a sentence into a list of words, and words[-1] gives the last one.
- text[::-1] reverses a string.
- For a palindrome I first remove spaces and punctuation with isalnum(), then compare the text with its reverse.
- String functions like upper() and lower() do not change the original, they give a new string.
