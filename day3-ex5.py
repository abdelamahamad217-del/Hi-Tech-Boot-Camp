print("Welcome to treasure game ")
print("find the safest place")
choose = input("where do you want to go? L or R: ").upper()
if choose == "L":
      hs = input("swim or wait? W or S: ").upper()
      if hs == "W":
            x = input("which door do you want to open? red, blue, yellow: ").lower()
            if x == "yellow":
                  print("you win!")
            else:
                  print("Game over!")
      else:
            print("game over!")
else:
      print("game over!")