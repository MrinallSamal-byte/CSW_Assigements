"""
Assignment 1 - Question 3
DesignandimplementaPythonprogramthatacceptsthenameofamonthfromthe L2,L3 userasastringinput.Theprogramshoulddetermineanddisplaythenumberofdays inthespecifiedmonth. ForFebruary,theprogramshouldidentifytheyear(leapor non-leapyear)first,beforedeterminingthenumberofdays(28or29days). MakeuseofDictionarydatastructuresformappingmonthstotheircorresponding numberofdays.Handlebothvalidandinvalidinputsbydisplayinganerrormessage iftheenteredmonthnameisincorrect. Input: Enterthenameofamonth: February Enterayear: 2024 Output: February2024has29days.
"""

# Solution for Question 3

def is_leap_year(year):
    """Check if a year is a leap year."""
    return (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)

def main():
    """Main function for Question 3"""
    # Dictionary mapping months to number of days
    months_days = {
        'january': 31,
        'february': 28,  # Will be adjusted for leap years
        'march': 31,
        'april': 30,
        'may': 31,
        'june': 30,
        'july': 31,
        'august': 31,
        'september': 30,
        'october': 31,
        'november': 30,
        'december': 31
    }
    
    # Get month name from user
    month = input("Enter the name of a month: ").lower().strip()
    
    # Validate month
    if month not in months_days:
        print("Error: Invalid month name entered.")
        return
    
    # For February, get the year to check for leap year
    if month == 'february':
        try:
            year = int(input("Enter a year: "))
            days = 29 if is_leap_year(year) else 28
            print(f"\n{month.capitalize()} {year} has {days} days.")
        except ValueError:
            print("Error: Invalid year entered.")
    else:
        # For other months, just display the number of days
        days = months_days[month]
        print(f"\n{month.capitalize()} has {days} days.")

if __name__ == "__main__":
    main()
