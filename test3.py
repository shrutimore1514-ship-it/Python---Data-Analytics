Employee_Name = input("Enter Employee Name:")
Working_Hours = float(input("Enter Working Hours Per Day:"))
Number_of_Days = int(input("Enter Number of Days Worked:"))
Payment_per_Hour = float(input("Enter Payment per Hour:"))

total_woriking_hours = Working_Hours * Number_of_Days
Total_Salary = total_woriking_hours * Payment_per_Hour 
Average_daily_salary = Total_Salary / Number_of_Days
Salary_after_tax = Total_Salary - (Total_Salary * 0.05)

print("-------------------------------------------------------------------------")

print("Employee Name:", Employee_Name)
print("Total Working Hours:", total_woriking_hours)
print("Total Salary:", Total_Salary)
print("Average Daily Salary:", Average_daily_salary)
print("Salary After Tax:", Salary_after_tax)
