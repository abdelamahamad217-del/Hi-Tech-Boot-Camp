
#    average exercise
student_marks = input("Enter student marks: ").split()

for n in range(len(student_marks)):
  student_marks[n] = int(student_marks[n])
print(student_marks)

total_marks = 0
for mark in student_marks:
  total_marks += mark

number_of_students = 0
for student in student_marks:
  number_of_students += 1

average_marks = round(total_marks / number_of_students)
print(f"Average marks: {average_marks}")
