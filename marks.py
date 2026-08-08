name = input("Enter your name: ")

maths = int(input("Enter Maths marks: "))
science = int(input("Enter Science marks: "))
python = int(input("Enter Python marks: "))

total = maths + science + python
average = total / 3

print("\nStudent:", name)
print("Total Marks:", total)
print("Average:", average)

if average >= 90:
    print("Grade: A")
elif average >= 75:
    print("Grade: B")
elif average >= 50:
    print("Grade: C")
else:
    print("Grade: Fail")
