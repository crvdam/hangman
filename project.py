import requests
import random
import sys
import re
from art import get_art

def main():
    print(get_art(9))
    word = get_word(get_difficulty(), "dictionary.txt")

    correct_letters = []
    letters_guessed = []
    wrong_guesses = 0

    # appends 0 for every letter in the random word, when all 0's switch to 1 the game is won
    for _ in range(len(word)):
        correct_letters.append(0)

    # while there still exist
    while 0 in correct_letters:

        print("\n" * 15)

        # Game over state
        if wrong_guesses == 8:
            print(end_game(0, word))
            sys.exit()

        print(get_art(wrong_guesses))

        # for each letter in the word prints either an underscore or a correctly guessed letter
        for i in range(len(word)):
            if correct_letters[i] == 0:
                print("_ ", end="")
            else:
                print(f"{word[i].upper()} ", end="")

        print("\n\nPrevious guesses: ", *letters_guessed, "\n")
        s = guess_letter()

        # tracks previous guesses
        if s.upper() not in letters_guessed and s not in word:
            letters_guessed.append(s.upper())
            wrong_guesses += 1

        # checks if guessed letter is in word
        for i in range(len(word)):
            if s == word[i]:
                correct_letters[i] = 1

    # You win state
    print(end_game(1, word))

def end_game(i, s):
    if i == 1:
        print("\n" * 15)
        print(get_art(10))
        print(f"You correctly guessed: {s.upper()}")

    else:
        print(get_art(8))
        print(f"The word you were looking for was: {s.upper()}")

    print("The definition of this word is: ", end="")
    print(*definition(s), "\n")
    return ("\nThanks for playing\n")


def get_difficulty():
    while True:
        difficulty = input("Choose a difficulty level: (1 - 9)\n>").strip()
        if re.search(r"^\d{1}$", difficulty):
            return int(difficulty)


def get_word(n, s):
    words = []

    try:
        with open(s) as file:
            for line in file:
                words.append(line.rstrip())

    except FileNotFoundError:
        sys.exit("Could not open dictionary.txt")

    word = words[random.randint(0,len(words))]

    # lowest difficulty will return a 3 letter word, highest difficulty returns anything above 10 letters
    if n == 9:
        while len(word) < 11:
            word = words[random.randint(0,len(words) - 1)]
    else:
        while len(word) != n + 2:
            word = words[random.randint(0,len(words) - 1)]

    return word


def guess_letter():
    while True:
        s = input("Guess a letter: ")
        if re.search(r"^[a-z]{1}$", s, re.IGNORECASE):
            return s.lower()


def definition(s):
    # Merriam-Webster API to find word definitions
    r = requests.get(f"https://www.dictionaryapi.com/api/v3/references/collegiate/json/{s}?key=dd3ec0fb-f937-484b-bdf2-a985ef9a77fd")
    o = r.json()
    return o[0]["shortdef"]


if __name__ == "__main__":
    main()

