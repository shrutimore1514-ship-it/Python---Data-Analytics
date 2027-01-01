#Q1. Write a python program to accept two numbers from the user and display their sum.

num1 = int(input("Enter first number:"))
num2 = int(input("Enter second number:"))
total = num1 + num2
print(total)

print("------------------------------------------------------------------------")
#Q2. write a python program to accept two numbers and perform addition(+), subtraction(-), multiplication(*), and dividion(/).

num1 = float(input("Enter first number:"))
num2 = float(input("Enter second number:"))
addition = num1 + num2
subtraction = num1 - num2
multiplication = num1 * num2
division = num1 / num2
print("Adition =", addition)
print("Subtraction =", subtraction)
print("Multiplication =", multiplication)
print("Division =", division)

print("-------------------------------------------------------------------------")

#Q3. write a python program to accept the length and width of a rectangle and calculates its area. formula: area = length * width

length = float(input("Enter the value for length:"))
width = float(input("Enter the value for Width:"))
Area = length * width
print("Area =", Area) 

print("-----------------------------------------------------------------------")

#Q4. write a python program to accept the principal amount, rate of interest and time for the user. calculate and display simple interest. formulas: SI = (P*R*T)/100

P = float(input("Enter the principal amount:"))
R = float(input("Enter the rate of interest:"))
T = float(input("Enter the time:"))
SI = P*R*T / 1001
print("Simple Interest =", SI )

print("-----------------------------------------------------------------------")

#Q5. write a program to accept an integer from the user and check whether it is even or odd using the modulus(%) operator.

num = int(input("Enter the number:"))

if num % 2 == 0:
    print("The number is Even")
else:
    print("The number is Odd")
    
print("------------------------------------------------------------------------")

#Q6. write a python program to accept an intger from user, covert it into a float and display both values with their data types.

num = int(input("Enter an integer:"))
num_float = float(num)

print("Integer value:", num )
print("Data Type:", type(num))

print("Float Value:", num_float)
print("Data Type:", type(num_float))

print("-----------------------------------------------------------------------")

#Q7. write a python program to accept marks in three subject, calculate the total marks and average, and display the reuslt.

sub1 = int(input("Enter marks for English:"))
sub2 = int(input("Enter marks for Maths:"))
sub3 = int(input("Enter marks for Science:"))
total = sub1 + sub2 + sub3
print("Total Marks:", total)
average = (sub1 + sub2 + sub3) / 3
print("Average Marks:", average)

print("------------------------------------------------------------------------")

#Q8. write a python program to accept temperature in celcius and onvert it into Fahrenheit. Formula: F = (C * 9/5) + 32.

c = float(input("Enter temperature in Celsius:"))
f = (c * 9/5) + 32
print("Temperature in Fahrenheit:", f)

print("-------------------------------------------------------------------------")

#Q9. Write a python program to create five variables containing an integer, float, string, Boolean and complex number. Display each value and its data type using the type() function.

a = 34
b = 86.5
c = "Shruti"
d = "True"
e =  5 + 3j

print("Integer value:", a, type(a))
print("Float value:", b, type(b))
print("Sting:", c, type(c))
print("Boolean value", d, type(d))
print("Complex Number", e, type(e))

print("-------------------------------------------------------------------------")

#Q10. Write a python program to accept two numbers and display the results of greater than (>), less than (<), euqal tp (==) and not equal to (!=).

a = int(input("Enter First Number"))
b = int(input("Enter Second Number"))

greater = a > b
less = a < b
Equal = a == b
Not_Equal = a != b

print("Greater Than:", greater)
print("Less Than:", less)
print ("Equal:", Equal)
print("NOT Equal to:", Not_Equal)

print("-----------------------------------------------------------------------------")
 
#Q10. Write a python program to accept two numbers from the user and swap their values using a third variable.

a = int(input("Enter First Number:"))
b = int(input("Enter Second Number:"))

temp = a
a = b
b = temp

print("After swapping:")
print("First number:", a)
print("Second number:", b)

print("--------------------------------------------------------------------------")

#Q12. Write a python program to accept time in seconds and convert it into minutes and remaining seconds using arithmetic operators. Example: 150 seconds = 2 minutes and 30 seconds.

seconds = int(input("Enter time in seconds:"))

minutes = seconds // 60
remaining_seconds = seconds % 60

print("Minutes:", minutes )
print("Remaining seonds:", remaining_seconds)