#importing datetime
from datetime import date

# get name as a string
user_name = str(input("What is your name?"))

# get age as an int
user_age = int(input("How old are you?"))

# storing the current year in a variable
current_year = date.today().year

# calculate birth year
birth_year = current_year - user_age

# print greeting
print('Hello', user_name + '! You were born in', birth_year)

# I originally set current_year = 2025, but was shown that I could import the date.
# Reference: GeeksforGeeks. (2025b, July 23). Working with dates in Python. GeeksforGeeks. https://www.geeksforgeeks.org/python/working-with-dates-in-python/