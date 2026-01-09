# Hangman.py
#### Video Demo: https://youtu.be/5ftYo7keWhw
##
### **dictionary.txt**
#### Contains all the words the game can choose from. The program will give an error if this file is not found.
### **art.py**
#### ASCII art is stored in art.py in the form of several print statements within a function.
### **test.txt**
#### Smaller dictionary used by pytest to test the get_word function
### **Goals:**
#### The goal of this project was to create a simple hangman game without looking at other implementations of hangman games. I wanted it to have the following features:
#### - be given a randomly chosen word from a dictionary
#### - display the word on screen but hidden, reveal letters for correct guesses
#### - keep track of previous incorrect guesses
#### - display some ASCII art in the terminal
#### - player can choose difficulty level
#### - as an extra challenge: give the definition of the word at the end of the game
### **How to play**
#### Run with hangman.py
#### The player will be prompted for a difficulty in range 1-9, 1 giving a 3-letter word, 2 a 4-letter word etc., to 9 giving a 11-letter word or more.
#### The player can input a guess.
#### Guessing all letters correctly will win the game, 8 incorrect guesses will lose the game.
### **Randomly chosen word**
#### I wanted to generate a randomly chosen word from the Merriam-Webster API by supplying it with a random number, however I could not get it to work.
#### To my knowledge to API only allows input of a word and returns information about that word. Instead, I stored a dictionary locally (cloud), appended it to a list
#### and generated a random word from that list.
#### The Merriam-Webster API was used to provide a word's definition at the end of the game.
### **Display**
#### A list keeps track of previous guesses and displays it in the terminal.
#### For each letter in the random word a 0 is appended to a seperate list, e.g. [0,0,0,0,0] for 'house'. Each time a correct letter is guessed a 0 will switch to 1.
#### Each 0 in this list displays an underscore, the game continues untill there are no more 0's or the maximum number of guesses has been reached.
#### The game keeps track of number of incorrect guesses and displays a hangman graphic accordingly.
#### If the player wins they will be given a 'You Win' graphic, the correctly guessed word and the definition of that word.
#### If the player loses they will instead get a 'Game Over' graphic, the word they were supposed to guess and the definition.
####

