a = 18
b= 16

# take 2 things and return True or False

print(a + b)

# logical operators
# not: reverses the boolean value. So True because

is_raining = bool(input("Is it raining?: Leave blank for False. Type something for True:"))

print(f"Is it not raining: {not is_raining}?")

# and operators works on 2 boolean values

is_raining = True
is_sunny = False

is_rainbow = is_raining and is_sunny

# [and] truth table (a and b)
#       a       b       result
#       T       T       T
#       T       F       F
#       F       T       F
#       F       F       F
# sort of like multiplying where 1 is T and 0 is F


# or operator works on 2 boolean values.

over_18= False
has_good_grades = False

discount = over_18 or has_good_grades
print(discount)

# [or] truth table (a or b)
#       a       b       result
#       T       T       T
#       T       F       T
#       F       F       T
#       F       F       F

# [not] truth table
#       a      result
#       T       F
#       F       T




print()
print("CHALLENGE 2: WEATHER ADVISOR")
print("-" * 40)
print("Create a program that gives clothing advice based on weather conditions.")
print("Rules:")
print("  If temperature > 75 AND not raining: 'Wear shorts and a t-shirt!'")
print("  If temperature <= 32 OR snowing: 'Wear a heavy coat and boots!'")
print("  Otherwise: 'Dress comfortably!'")
print()

# TODO: Create a variable called 'temperature' and assign it a number (try 80 first)
# TODO: Create a variable called 'is_raining' and assign it True or False
# TODO: Create a variable called 'is_snowing' and assign it True or False
# TODO: Write an if statement using 'and' and 'not': if temperature > 75 and not is_raining
# TODO: Inside the if, print "Wear shorts and a t-shirt!"
# TODO: Add an else statement
# TODO: Inside the else, write another if using 'or': if temperature <= 32 or is_snowing
# TODO: Inside that if, print "Wear a heavy coat and boots!"
# TODO: Add a final else that prints "Dress comfortably!"
# TODO: Test with different values:
#       Try: temp=80, raining=False, snowing=False
#       Try: temp=25, raining=False, snowing=True
#       Try: temp=60, raining=True, snowing=False