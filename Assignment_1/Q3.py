month_days = {
    "January": 31, "February": 28, "March": 31, "April": 30,
    "May": 31, "June": 30, "July": 31, "August": 31,
    "September": 30, "October": 31, "November": 30, "December": 31
}

month = input("Enter the name of a month: ")
year = int(input("Enter a year: "))

if month in month_days:
    days = month_days[month]
    if month == "February":
        if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
            days = 29
    print(f"{month} {year} has {days} days.")
else:
    print("Error: Invalid month name.")
