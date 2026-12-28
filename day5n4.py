
   # the sum of even numbers bn 1-100

total = 0
for number in range(1, 101):
  if number % 2 == 0:
    total = total + number
print(total)
 
 # other method
 
total2 = 0
for number in range(2, 101,2):
    total2 = total2 + number
print(total2)
