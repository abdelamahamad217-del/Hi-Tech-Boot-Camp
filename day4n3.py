
import random

test_seed = int(input("create a seed number: "))
random.seed("test_seed")
# print(random.random())
namesAsCSV = input("Give me everybody's names, separated by a comma.")
names = namesAsCSV.split(",")
num_items = len(names)
random_choice = random.randint(0,num_items-1)
ppay = names[random_choice]
print(ppay + "is going to buy a meal today")
