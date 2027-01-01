#Q1. Create a variable to store your name, age, and city. Then print all three values.

name = "Shruti"
age = 21
city = "Mumbai"

print(name)
print(age)
print(city)

#Q2. Create one integer, one float, one string, and one boolean variable. print each value.

a = 10
b = 3.14
c = "Shruti"
d = True

print(a)
print(b)
print(c)
print(d)

#Q3. Use type() function to display the data type of these values: 45, 12.8, "Python", and false.

print(type(45))
print(type(12.8))
print(type("Python"))
print(type(False))

#Q4. Write a program that prints your name, course, and college on three seperate lines using \n.

print("Shruti\nBsc.Cpmputer Science\nSmt.K.G.Mittal College")

#Q5. Print the words Python, Java, and SQL in columns using the tab escape sequence \t.

print("Python\tJava\tSQL") 

#Q6. Create variables for a product name, price, and quantity. print the details and calculates the total amount.

product_name = "NoteBook"
price = 80
quantity = 6

total_amount = price * quantity

print("Products Name:", product_name)
print("Price:", price)
print("Quantity:", quantity)
print("Total Amount:", total_amount)

#Q7. Print the exact sentence: She said, "I am learning Python." Use an appropriate escape sequence.

print("She said, \"I am learning python.\"")

#Q8. Create a variable x with the value 100. Change it to 99.5 then to "Python". print its value and type afer each change.

x = 100
print(x)
print(type(x))

x = 99.5
print(x)
print(type(x))

x = "Python"
print(x)
print(type(x))

#Q9. Print the following path correctly: C:\Users\Students\Documents. Use a suitable escape sequence.

print("C:\\Users\\Students\\Documentations")

#10. Create variables for a student's name, roll number, percentage, and pass status. print each value with its data type.

students_name = "Shruti"
roll_no = 27
percentage = 85.5
pass_status = True

print("Student's Name:", students_name, type(students_name))
print("Roll No:", roll_no, type(roll_no))
print("Percentage:", percentage, type(percentage))
print("Pass Status:", pass_status, type(pass_status))

#Q11. Write a program that displays a simple bill with item name, price, qyantity, and total using print() and an f-string.

item_name = "Notebook"
price = 75
quantity = 6

total = price * quantity 

print("------Bill------")
print(f"Item Name: {item_name}")
print(f"Price: {price}")
print(f"Quantity: {quantity}")
print(f"Total Amount: {total}")
print("------------------")

#Q12. Create atleast six variables using six different python data types. Display each variables value and data type

a = "Shruti"
b = 78
c = 86.4
d = True
e = [10, 20, 30]
f = {"name": "shruti", "age": 21}

print(a, type(a))
print(b, type(b))
print(c, type(c))
print(d, type(d))
print(e, type(e))
print(f, type(f))

#Q13. Use \n, \t, and \\ in one program and print a nearly formatted output of your choice.

print("---------------------")

print("Name:\tShruti")
print("Course:\tBsc Computer Science")
print("College:\tSmt.K.G.Mittal College")

print("\n--------SKILLS---------")

print("Python")
print("HTML")
print("CSS")

print("\nFile Path: c:\\Users\\Shruti\\Python")

#Q14.Predict the output and identify the datatype of each variable.

a = 10
b = 10.5
c = "10"
d = True

print(type(a), type(b), type(c), type(d))

#Q15. Create a formatted student report using variables for name, roll number, three subject marks, total, and percentage. Print the report neatly and show the data type of each variable.

student_name = "Shruti"
roll_number = 27
english_marks = 85
maths_marks = 75
science_marks = 78
total_marks = english_marks + maths_marks + science_marks
percentage = (total_marks / 300) * 100

print("------Students Report Card------")

print(f"Name: {student_name}")
print(f"Roll Number: {roll_number}")
print(f"English Marks: {english_marks}")
print(f"Maths Marks: {maths_marks}")
print(f"Science Marks: {science_marks}")

print ("--------------------------------")

print(f"Total Marks: {total_marks}")
print(f"Percentage: {percentage}%")

print("\n----------Data Types----------")
print("Name:", type(student_name))
print("Roll Number:", type(roll_number))
print("English Marks:", type(english_marks))
print("Maths Marks:", type(maths_marks))
print("Science Marks:", type(science_marks))
print("Total Marks:", type(total_marks))
print("Percentage:", type(percentage))

