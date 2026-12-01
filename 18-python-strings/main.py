text = input("Enter a sentence: ").strip()

if text == "":
    print("Nothing entered. Please type a sentence.")
else:
    words = text.split()

    vowels = 0
    for letter in text.lower():
        if letter in "aeiou":
            vowels = vowels + 1

    cleaned = ""
    for letter in text.lower():
        if letter.isalnum():
            cleaned = cleaned + letter

    print()
    print("Length      :", len(text), "characters")
    print("Words       :", len(words))
    print("Vowels      :", vowels)
    print("Uppercase   :", text.upper())
    print("Lowercase   :", text.lower())
    print("Capitalized :", text.capitalize())
    print("First word  :", words[0])
    print("Last word   :", words[-1])
    print("Reversed    :", text[::-1])

    if cleaned == "":
        print("Palindrome  : cannot check, no letters or digits")
    elif cleaned == cleaned[::-1]:
        print("Palindrome  : Yes")
    else:
        print("Palindrome  : No")
