from project.project import definition, get_word, end_game
from art import get_art

def test_definition():
    assert definition("a") == ['the 1st letter of the English alphabet', 'a graphic representation of this letter', 'a speech counterpart of orthographic a']

def test_get_art():
    assert get_art(10) == ("""
                                 _
    _   _  ___  _   _  __      _(_)_ __
   | | | |/ _ \| | | | \ \ /\ / / | '_  |
   | |_| | (_) | |_| |  \ V  V /| | | | |
    \__, |\___/ \__,_|   \_/\_/ |_|_| |_|
    |___/

        """)

def test_get_word():
    assert get_word(1, "test.txt") == "bus"
    assert get_word(2, "test.txt") == "pool"

def test_end_game():
    assert end_game(1, "apple") == "\nThanks for playing\n"

