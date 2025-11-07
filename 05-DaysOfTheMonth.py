#I define each month as a key in a dictionary with the number of days as the value
months = {
    'january': 31, 'jan': 31, #I include shortenings as keys too
    'february': 28, 'feb': 28,
    'march': 31, 'mar': 31,
    'april': 30, 'apr': 30,
    'may': 31,
    'june': 30, 'jun': 30,
    'july': 31, 'jul': 31,
    'august': 31, 'aug': 31,
    'september': 30, 'sep': 30, 'sept': 30,
    'october': 31, 'oct': 31,
    'november': 30, 'nov': 30,
    'december': 31, 'dec': 31
}

month_input = input("Enter month name: ").strip().lower() #I prompt the user to input a month name and convert it to lowercase and remove extra spaces

while month_input not in months: #I use a while loop to repeat the prompt until valid input is given
    print("Invalid month name. Try again.")
    month_input = input("Enter month name: ").strip().lower()

if month_input.startswith("feb"): #If statement works if user's input starts with "feb" which covers both "february" and "feb"
    leap = input("Is it during a leap year? (yes/no): ").strip().lower()
    days = 29 if leap.startswith("y") else 28 #I use a conditional expression to set days based on leap year input
else:
    days = months[month_input] #I retrieve the number of days from the dictionary

print(f"{month_input.capitalize()} has {days} days.") #Finally, I print the result with the month name capitalized