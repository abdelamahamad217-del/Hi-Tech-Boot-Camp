
# challenge1- picking a random words and checking answers

# import random

# word_list = ["ardvark","baboon","camel"]
# chosen_word = random.choice(word_list)

# guess = input("Guess a letter: ").lower()

# for letter in chosen_word:
#     if letter == guess:
#         print("Right")
#     else:
#         print("wrong")

        # challenge2
# import random

# word_list = ["ardvark","baboon","camel"]
# chosen_word = random.choice(word_list)
# print(f'pssst, the solution is {chosen_word}')
# display = []
# word_length = len(chosen_word)
# for _ in range(word_length):
#     display+= "_"
#     print(display)
# guess = input("Guess a letter: ").lower()
# for position in range(word_length):
#    letter = chosen_word[position]
#    if letter == guess:
#        display[position] = letter
# print(display)

    #challenge 3



# import random

# word_list = ["ardvark", "baboon", "camel"]

# chosen_word = random.choice(word_list)

# word_length = len(chosen_word)

# display = []

# for _ in range(word_length):
#     display.append("_")

# end_of_game = False

# while not end_of_game:

#     guess = input("Guess a letter: ").lower()

#     for position in range(word_length):

#         letter = chosen_word[position]

#         print(f"Current position: {position}")
#         print(f"Current letter: {letter}")
#         print(f"Guessed letter: {guess}")

#         if letter == guess:
#             display[position] = letter

#     print(display)

#     if "_" not in display:
#         end_of_game = True
#         print("You win!")


        # challenge 4


# import random

 
# stages = [
#     r"""
#   +---+

#   |   |
#   O   |
#  /|\  |
#  / \  |
#       |
# =========
# """,
#     r"""
#   +---+

#   |   |
#   O   |
#  /|\  |
#  /    |
#       |
# =========
# """,
#     r"""
#   +---+

#   |   |
#   O   |
#  /|\  |
#       |
#       |
# =========
# """,
#     r"""
#   +---+

#   |   |
#   O   |
#  /|   |
#       |
#       |
# =========
# """,
#     r"""
#   +---+

#   |   |
#   O   |

#   |   |
#       |
#       |
# =========
# """,
#     r"""
#   +---+

#   |   |
#   O   |
#       |
#       |
#       |
# =========
# """,
#     r"""
#   +---+

#   |   |
#       |
#       |
#       |
#       |
# =========
# """,
# ]
# end_of_game = False
# word_list = ["ardvark", "baboon", "camel"]
# chosen_word = random.choice(word_list)
# word_length = len(chosen_word)

# lives = 6


# display = []
# for _ in range(word_length):
#     display += "_"

# while not end_of_game:
#     guess = input("Guess a letter: ").lower()

    
#     for position in range(word_length):
#         letter = chosen_word[position]
#         if letter == guess:
#             display[position] = letter


#     if guess not in chosen_word:
#         lives -= 1
#         if lives == 0:
#             end_of_game = True
#             print("You lose.")

#     print(f"{' '.join(display)}")

    
#     if "_" not in display:
#         end_of_game = True
#         print("You win.")

#     print(stages[lives])

    # challenge 5

# import random


# stages = ['''
#   +---+
#   |   |
#   O   |
#  /|\  |
#  / \  |
#       |
# =========
# ''', '''
#   +---+
#   |   |
#   O   |
#  /|\  |
#  /    |
#       |
# =========
# ''', '''
#   +---+
#   |   |
#   O   |
#  /|\  |
#       |
#       |
# =========
# ''', '''
#   +---+
#   |   |
#   O   |
#  /|   |
#       |
#       |
# =========
# ''', '''
#   +---+
#   |   |
#   O   |
#   |   |
#       |
#       |
# =========
# ''', '''
#   +---+
#   |   |
#   O   |
#       |
#       |
#       |
# =========
# ''', '''
#   +---+
#   |   |
#       |
#       |
#       |
#       |
# =========
# ''']


# word_list = [
#     "python", "terminal", "keyboard", "lantern",
#     "compass", "glacier", "volcano", "whisper",
#     "pyramid", "horizon", "mystery", "phantom",
#     "journey", "crystal", "thunder", "orchard",
#     "captain", "library", "diamond", "eclipse"
# ]


# chosen_word = random.choice(word_list)
# word_length = len(chosen_word)


# end_of_game = False
# lives = 6


# logo = r"""
#     __  __   ___     _   __   ______     __  ___    ___     _   __
#    / / / /  /   |   / | / /  / ____/    /  |/  /   /   |   / | / /
#   / /_/ /  / /| |  /  |/ /  / / __     / /|_/ /   / /| |  /  |/ /
#  / __  /  / ___ | / /|  /  / /_/ /    / /  / /   / ___ | / /|  /
# /_/ /_/  /_/  |_|/_/ |_/   \____/    /_/  /_/   /_/  |_|/_/ |_/

# """

# print(logo)


# display = []

# for _ in range(word_length):
#     display.append("_")


# guessed_letters = []


# while not end_of_game:

#     print(f"\nLives remaining: {lives}")
#     print(f"{' '.join(display)}")

    
#     guess = input("Guess a letter: ").lower()

    
#     if len(guess) != 1 or not guess.isalpha():
#         print("Please enter only one letter.")
#         continue

   
#     if guess in guessed_letters:
#         print(f"You already guessed '{guess}'. Try another letter.")
#         continue

#     guessed_letters.append(guess)

    
#     if guess in chosen_word:

#         print("Correct guess!")

#         for position in range(word_length):
#             letter = chosen_word[position]

#             if letter == guess:
#                 display[position] = letter

#     else:
#         print(f"You guessed '{guess}'. That's not in the word.")
#         print("You lose a life.")

#         lives -= 1

    
#     print(stages[lives])

    
#     if "_" not in display:
#         print(f"YOU WIN! The word was {chosen_word}.")
#         end_of_game = True

    
#     elif lives == 0:
#         print(f"YOU LOSE! The chosen word was {chosen_word}.")
#         end_of_game = True

# print("Thanks for playing!")
