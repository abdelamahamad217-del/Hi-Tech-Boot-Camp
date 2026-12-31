
print("Welcome to the love calculator!")
name1 = input("What is your name? \n")
name2 = input("What is their name? \n")
combine = name1 + name2
lowercase = combine.lower()
T = lowercase.count("t")
R = lowercase.count("r")
U = lowercase.count("u")
E = lowercase.count("e")
TRUE = T + R + U + E 

L = lowercase.count("l")
O = lowercase.count("o")
V = lowercase.count("v")
E = lowercase.count("e")

LOVE = L + O + V + E

love_score = int(str(TRUE) + str(LOVE))


if (love_score < 10) or (love_score > 90):
    print(f"your love score is {love_score}, you go together like coke and mentos")

elif ( love_score >= 40) and (love_score <= 50):
    print(f"your score is {love_score}, you are alright together .")
else:
    print(f"your score is {love_score}")
