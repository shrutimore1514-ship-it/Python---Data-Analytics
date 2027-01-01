name = input("Enter your name:")
roll_no = int(input("Enter your roll no:"))

a = int(input("Enter Enghlish marks:"))
b = int(input("Enter Maths marks:"))
c = int(input("Enter Geography marks:"))

total = a + b + c
average = total/3

percentage = (total/300) * 100
print("Students Result")
print("Name:", name)
print("Roll Number:", roll_no)
print("Total Marks:", total)
print("Average Marks:", average)
print("Percentage:", percentage)