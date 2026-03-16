# =============================================================================
#           WELCOME TO PYTHON — A COMPLETE BEGINNER'S GUIDE
#           Estimated Time: 4 to 5 Hours
#           No prior programming knowledge required!
# =============================================================================

# HOW TO USE THIS FILE:
# - Read each section carefully like a book.
# - When you see a code example, try running it yourself.
# - Don't rush. Take breaks between sections.
# - Try changing the examples slightly to see what happens!




# ===== SECTION 1: WHAT IS PROGRAMMING? =====

# Q: What exactly IS programming?
#
# A: Imagine you want to teach your younger sibling how to make a cup of tea.
#    You would give them step-by-step instructions:
#
#    Step 1: Boil water.
#    Step 2: Pour water into a cup.
#    Step 3: Add a tea bag.
#    Step 4: Wait 2 minutes.
#    Step 5: Add sugar if you like.
#
#    Programming is EXACTLY the same thing — but instead of telling a person,
#    you are giving step-by-step instructions to a COMPUTER.
#
#    A program is simply a set of instructions that a computer follows.


# Q: Why do we even need programming?
#
# A: Computers are incredibly fast and never get tired.
#    But computers are also very dumb — they cannot think on their own.
#    They need humans to tell them EXACTLY what to do, step by step.
#
#    Without programming:
#    - There would be no smartphones.
#    - No Google, no YouTube, no Instagram.
#    - No online shopping, no digital banking.
#    - Hospitals couldn't store patient records digitally.
#    - Rockets couldn't be launched into space.
#
#    Programming gives humans a way to talk to computers and make them useful.


# Q: Where is programming used in real life?
#
# A: Everywhere! Here are some everyday examples:
#
#    - When you search something on Google     → That's a program running.
#    - When Netflix suggests a movie for you   → That's a program running.
#    - When your phone unlocks with your face  → That's a program running.
#    - When you get an OTP on your phone       → That's a program running.
#    - When a traffic signal changes colour    → That's a program running.
#    - When you use a calculator app           → That's a program running.
#
#    From medicine to music, from farming to space — programs are everywhere.


# Q: How does a program actually work inside a computer?
#
# A: Think of it like this:
#
#    YOU (Human) → write instructions in a language (like Python)
#           ↓
#    COMPUTER reads those instructions one by one, from top to bottom
#           ↓
#    COMPUTER performs each action and shows you the result
#
#    Computers only understand electricity (ON = 1, OFF = 0).
#    Programming languages like Python are human-friendly "middlemen"
#    that translate your instructions into something the computer understands.
#
#    You don't need to worry about the 0s and 1s.
#    Python handles all of that for you!




# ===== SECTION 2: WHAT IS PYTHON? =====

# Q: What is Python?
#
# A: Python is a programming language — a way to write instructions for a computer.
#
#    Just like humans have different languages (English, Hindi, Spanish),
#    computers also understand different programming languages.
#    Python is one of the most popular ones.
#
#    Python was created by Guido van Rossum and first released in 1991.
#    The name "Python" actually comes from the TV show "Monty Python's Flying Circus"!


# Q: Why should I learn Python and not some other language?
#
# A: Great question! Here's why Python is perfect for beginners:
#
#    1. It reads almost like plain English.
#       Example: print("Hello") — even a non-programmer can guess what this does!
#
#    2. It is used everywhere:
#       - Artificial Intelligence (AI) and Machine Learning
#       - Web development (Instagram, Dropbox are built with Python!)
#       - Data Science and Research
#       - Automation (making your computer do boring tasks for you)
#       - Game development, Cybersecurity, and much more.
#
#    3. It has a huge friendly community — millions of people use it.
#       If you are ever stuck, help is always one Google search away.
#
#    4. It is FREE. You don't need to pay anything to use Python.


# Q: How do I run a Python file?
#
# A: There are two easy ways:
#
#    WAY 1 — Using an IDE (Recommended for beginners):
#    An IDE is a software that helps you write and run code easily.
#    Popular choices: VS Code, PyCharm, Thonny (simplest for beginners)
#    Just open the IDE, write your code, and click the RUN button.
#
#    WAY 2 — Using Terminal / Command Prompt:
#    Save your file as something.py
#    Open terminal and type:  python something.py
#    Press Enter and see the result!
#
#    For now, just use whatever your teacher/instructor has set up.
#    The important thing is to start writing code, not to worry about tools.




# ===== SECTION 3: VARIABLES =====

# Q: What is a variable?
#
# A: A variable is like a labelled box where you store information.
#
#    Imagine you have a box.
#    You write "my_age" on the outside of the box.
#    You put the number 20 inside the box.
#
#    Later, whenever you need to know your age, you just open the "my_age" box.
#
#    In Python, creating a variable looks like this:
#    variable_name = value

my_age = 20
my_name = "Riya"
my_city = "Mumbai"

# Q: How do I see what's inside a variable?
#
# A: Use the print() function to display it on screen.

print(my_age)    # Output: 20
print(my_name)   # Output: Riya
print(my_city)   # Output: Mumbai


# Q: Can I change what's inside a variable?
#
# A: Yes! That's exactly why it's called a VARIable — the value can VARY (change).

score = 10
print(score)    # Output: 10

score = 50      # We updated the value inside the "score" box
print(score)    # Output: 50


# Q: Are there any rules for naming variables?
#
# A: Yes, a few simple ones:
#
#    ALLOWED:
#    - Use letters, numbers, and underscores ( _ )
#    - Must START with a letter or underscore (not a number)
#    - Example: my_name, age1, _score, total_marks
#
#    NOT ALLOWED:
#    - Spaces in the name:    my name = "Riya"    ← ERROR!
#    - Starting with number:  1score = 10          ← ERROR!
#    - Special characters:    my-name = "Riya"    ← ERROR!
#
#    GOOD HABIT: Use lowercase with underscores for variable names.
#    Example: first_name, phone_number, bank_balance




# ===== SECTION 4: DATA TYPES =====

# Q: What are data types?
#
# A: Not all information is the same type.
#    Your name is text. Your age is a number. Your bank balance has decimals.
#
#    Python uses different "data types" to handle different kinds of information.
#    Let's look at the 4 most important ones for beginners.


# ---- DATA TYPE 1: Integer (int) ----
#
# Q: What is an integer?
#
# A: Integers are whole numbers — no decimal points.
#    Positive or negative, it doesn't matter. Just no fractions.
#
#    Real-life examples: age, number of students, number of apples

number_of_students = 35
temperature = -5
floors_in_building = 12

print(number_of_students)    # Output: 35
print(temperature)           # Output: -5


# ---- DATA TYPE 2: Float (float) ----
#
# Q: What is a float?
#
# A: Floats are numbers WITH a decimal point.
#    "Float" comes from "floating point" — the decimal point can float around.
#
#    Real-life examples: price, height, weight, temperature in degrees

price_of_mango = 45.50
height_in_meters = 1.75
pi_value = 3.14159

print(price_of_mango)     # Output: 45.5
print(height_in_meters)   # Output: 1.75


# ---- DATA TYPE 3: String (str) ----
#
# Q: What is a string?
#
# A: A string is any text — a single character, a word, a sentence, anything.
#    You always put strings inside quotes (single or double, both work).
#
#    Real-life examples: your name, a message, an address, an email

first_name = "Arjun"
greeting = 'Hello, how are you?'
city_name = "New Delhi"

print(first_name)    # Output: Arjun
print(greeting)      # Output: Hello, how are you?


# ---- DATA TYPE 4: Boolean (bool) ----
#
# Q: What is a boolean?
#
# A: A boolean can only have TWO values: True or False.
#    That's it. Nothing else.
#
#    Think of a light switch — it is either ON or OFF.
#    Booleans work the same way.
#
#    Real-life examples: Is the door open? Is the user logged in? Is it raining?
#
#    IMPORTANT: True and False must start with a CAPITAL letter in Python.

is_raining = True
is_logged_in = False
has_completed_homework = True

print(is_raining)           # Output: True
print(is_logged_in)         # Output: False


# Q: How do I find out what data type a variable is?
#
# A: Use the built-in type() function. Very useful for checking!

age = 21
name = "Priya"
gpa = 8.5
is_student = True

print(type(age))         # Output: <class 'int'>
print(type(name))        # Output: <class 'str'>
print(type(gpa))         # Output: <class 'float'>
print(type(is_student))  # Output: <class 'bool'>




# ===== SECTION 5: THE PRINT FUNCTION =====

# Q: What is the print() function and why do we use it?
#
# A: print() is how your program SHOWS something on the screen.
#    Without print(), your program runs silently — you see nothing!
#
#    Think of it as your program "speaking" to you.

print("Hello, World!")           # Output: Hello, World!
print(42)                        # Output: 42
print(3.14)                      # Output: 3.14


# Q: Can I print multiple things in one line?
#
# A: Yes! Just separate them with commas inside print().
#    Python automatically adds a space between them.

name = "Kavya"
age = 19

print("My name is", name)              # Output: My name is Kavya
print("I am", age, "years old.")       # Output: I am 19 years old.
print(name, "is", age, "years old.")   # Output: Kavya is 19 years old.


# Q: Can I print text and a variable together in a neater way?
#
# A: Yes! Use an f-string. Put an 'f' before the quote, then use {} for variables.
#    This is the most popular and readable method.

city = "Bangalore"
population = 12000000

print(f"I live in {city}.")
# Output: I live in Bangalore.

print(f"The population of {city} is {population}.")
# Output: The population of Bangalore is 12000000.


# Q: What if I want to print a blank line to create space?
#
# A: Just use print() with nothing inside it.

print("Line 1")
print()               # This prints a blank line
print("Line 3")
# Output:
# Line 1
#
# Line 3




# ===== SECTION 6: TAKING USER INPUT =====

# Q: What if I want the user to type something into my program?
#
# A: Use the input() function!
#    When Python sees input(), it PAUSES and waits for the user to type something.
#    Whatever the user types gets stored in a variable.
#
#    Syntax:  variable_name = input("Message to show the user: ")

# NOTE: The lines below will ask YOU to type something when you run this file.
#       Go ahead and try it!

# Example 1: Asking for the user's name
user_name = input("What is your name? ")
print(f"Hello, {user_name}! Welcome to Python.")

# Example 2: Asking for the user's favourite colour
fav_colour = input("What is your favourite colour? ")
print(f"Oh nice! {fav_colour} is a great colour!")


# Q: What does input() always give me back?
#
# A: VERY IMPORTANT — input() ALWAYS returns a string, no matter what the user types.
#
#    Even if the user types the number 25, Python treats it as the TEXT "25",
#    not the number 25.
#
#    This will become very important in the next section. Keep this in mind!




# ===== SECTION 7: TYPE CASTING =====

# Q: What is type casting?
#
# A: Type casting means converting one data type into another.
#
#    Real-life analogy: Imagine water. It can be liquid (water), solid (ice),
#    or gas (steam). It's the same thing, just in a different "type" or form.
#
#    In Python, you can convert:
#    - string to integer  →  int()
#    - string to float    →  float()
#    - integer to string  →  str()
#    - integer to float   →  float()
#    - float to integer   →  int()   (WARNING: this cuts off the decimal part!)

# Converting string to integer
age_as_text = "25"           # This is a string, NOT a number
age_as_number = int("25")    # Now it is an integer

print(type(age_as_text))     # Output: <class 'str'>
print(type(age_as_number))   # Output: <class 'int'>


# Converting string to float
price_text = "99.99"
price_number = float("99.99")

print(type(price_text))      # Output: <class 'str'>
print(type(price_number))    # Output: <class 'float'>


# Converting integer to string
my_score = 95
my_score_text = str(95)

print(type(my_score))        # Output: <class 'int'>
print(type(my_score_text))   # Output: <class 'str'>


# Converting float to integer (careful — decimal is CUT OFF, not rounded!)
height = 5.9
height_int = int(5.9)

print(height_int)            # Output: 5  (not 6! The .9 is simply removed)


# Q: Why would I ever need type casting?
#
# A: The most common reason is when working with user input.
#    Remember: input() always gives you a STRING.
#    If you want to do MATH with what the user typed, you MUST convert it first.

# Example: User enters their age, and we do math with it
raw_age = input("Enter your age: ")           # raw_age is a STRING
age_in_numbers = int(raw_age)                 # Now it is an INTEGER
age_after_10_years = age_in_numbers + 10      # Now we can do math!

print(f"In 10 years, you will be {age_after_10_years} years old.")


# Shorter version — convert right away on the same line:
birth_year = int(input("Enter your birth year: "))
current_year = 2026
your_age = current_year - birth_year

print(f"You are approximately {your_age} years old.")




# ===== SECTION 8: CASTING USER INPUT TO INTEGER AND FLOAT =====

# Q: Can I always convert any user input to int() or float()?
#
# A: Only if the user actually typed a valid number.
#    If the user types "hello" and you try to do int("hello"), Python will crash!
#    For now, trust that the user will type numbers when asked for numbers.
#    (Handling bad input is a more advanced topic.)

# Example: Taking two numbers from the user and adding them
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))
total = num1 + num2

print(f"The sum of {num1} and {num2} is {total}.")

# Example: Calculating area of a rectangle
length = float(input("Enter the length of the rectangle: "))
width = float(input("Enter the width of the rectangle: "))
area = length * width

print(f"The area of your rectangle is {area} square units.")


# Q: When should I use int() and when should I use float() for user input?
#
# A: Simple rule:
#    - If the answer will always be a whole number (age, count, year) → use int()
#    - If the answer might have decimals (price, height, marks) → use float()
#    - When unsure, float() is safer because it can handle whole numbers too.
#      float("5") gives 5.0 — which still works perfectly fine for math.




# ===== SECTION 9: STRING AND INTEGER CONCATENATION =====
#          !! VERY IMPORTANT — A COMMON BEGINNER MISTAKE !!

# Q: What is concatenation?
#
# A: Concatenation simply means JOINING things together.
#    The word comes from "con" (together) + "catena" (chain).
#    Think of it like linking train compartments together.
#
#    For strings, the + operator is used to join them:

first = "Good"
second = " Morning"
full_greeting = first + second

print(full_greeting)    # Output: Good Morning


# You can also join a string with another string directly:
print("Hello" + " " + "World!")    # Output: Hello World!


# Q: What happens if I try to add (concatenate) a string and an integer?
#
# A: Python will give you a TypeError. Let's see it happen:

# UNCOMMENT THE LINES BELOW TO SEE THE ERROR (then comment them back):
# name = "Rohan"
# age = 22
# message = "My name is " + name + " and I am " + age + " years old."
# print(message)
#
# ERROR: TypeError: can only concatenate str (not "int") to str
#
# WHY DOES THIS HAPPEN?
# Think of it like this: you can glue paper to paper, but you cannot glue
# paper to a rock directly. String and integer are different "materials".
# Python doesn't know whether you want:
#   - "22" (the text)
#   - 22   (the number to do math with)
# So instead of guessing, Python simply refuses and shows an error.
# This is actually Python PROTECTING you from accidentally doing the wrong thing!


# Q: How do I fix this? How do I mix strings and numbers properly?
#
# A: There are 3 correct ways. Learn all three!

name = "Rohan"
age = 22

# METHOD 1 — Convert the integer to a string using str()
message1 = "My name is " + name + " and I am " + str(age) + " years old."
print(message1)
# Output: My name is Rohan and I am 22 years old.

# METHOD 2 — Use commas in print() (simplest for printing)
print("My name is", name, "and I am", age, "years old.")
# Output: My name is Rohan and I am 22 years old.

# METHOD 3 — Use an f-string (most modern and recommended!)
message3 = f"My name is {name} and I am {age} years old."
print(message3)
# Output: My name is Rohan and I am 22 years old.


# Q: What about adding two numbers together? Is that different?
#
# A: Yes, completely different! When BOTH values are integers or floats,
#    the + operator does ACTUAL MATH, not joining.

num_a = 10
num_b = 5
result = num_a + num_b
print(result)    # Output: 15  (math addition, not "105")


# But what about "10" + "5" (both as strings)?
str_a = "10"
str_b = "5"
result2 = str_a + str_b
print(result2)   # Output: 105  (string joining, not math!)

# THIS IS A VERY COMMON BUG FOR BEGINNERS.
# If you get user input and forget to convert it with int() or float(),
# "10" + "5" will give you "105" instead of 15!

# ALWAYS remember: input() gives STRING, so convert before doing math.


# ---- QUICK SUMMARY OF WHAT YOU HAVE LEARNED SO FAR ----
#
#  Concept          | What it is                           | Example
#  -----------------|--------------------------------------|---------------------
#  Variable         | A labelled box to store data         | name = "Aarav"
#  int              | Whole number                         | age = 20
#  float            | Number with decimal                  | price = 49.99
#  str              | Text / words                         | city = "Pune"
#  bool             | True or False only                   | is_valid = True
#  print()          | Show something on screen             | print("Hi!")
#  input()          | Take text from user (always string)  | x = input("Enter: ")
#  int()            | Convert to integer                   | int("25") → 25
#  float()          | Convert to float                     | float("3.5") → 3.5
#  str()            | Convert to string                    | str(100) → "100"
#  f-string         | Mix text and variables neatly        | f"Hello {name}"
#  + with strings   | Joins text together                  | "Hi" + " there"
#  + with numbers   | Does math                            | 10 + 5 → 15




# ===== PRACTICE EXERCISES =====
# Read the problems carefully.
# Write your solution BELOW each problem.
# Use only the concepts taught in this file.
# No solutions are provided — think it through!
# Create a python file ouutside of this project folder for each solution like Exercise1Sol.py for first exercise and so on 
# where you will wirte solution for each problem 

# --------------------------------------------------
# EXERCISE 1: Your Personal Introduction Card
# --------------------------------------------------
# Write a Python program that:
# 1. Asks the user to enter their full name.
# 2. Asks the user to enter their age.
# 3. Asks the user to enter their favourite hobby.
# 4. Prints a nicely formatted introduction like:
#
#    =============================
#    Hi! My name is Aarav Sharma.
#    I am 21 years old.
#    My favourite hobby is reading.
#    =============================
#
# HINT: Use input() to collect information.
#       Use print() with f-strings or commas to display it nicely.
#       Remember to add the lines of "=" as shown above.

# Write your solution here:


# --------------------------------------------------
# EXERCISE 2: Simple Bill Calculator
# --------------------------------------------------
# Write a Python program that:
# 1. Asks the user to enter the price of Item 1 (can have decimals).
# 2. Asks the user to enter the price of Item 2 (can have decimals).
# 3. Asks the user to enter the price of Item 3 (can have decimals).
# 4. Calculates the total price of all three items.
# 5. Prints the total in a message like:
#    "The total bill for your 3 items is: 345.75"
#
# HINT: Use float() to convert user input before doing math.
#       Use + to add the three prices together.

# Write your solution here:


# --------------------------------------------------
# EXERCISE 3: Future Age Calculator
# --------------------------------------------------
# Write a Python program that:
# 1. Asks the user to enter their current age.
# 2. Asks the user to enter a future year (example: 2050).
# 3. Calculates how old the user will be in that future year.
#    (Assume current year is 2026)
# 4. Prints a message like:
#    "In the year 2050, you will be 44 years old!"
#
# THINKING CHALLENGE:
#    How will you figure out how old someone will be in a future year?
#    What math will you need to do?
#    Tip: Think about the difference between years.
#
# HINT: Use int() for ages and years since they are whole numbers.

# Write your solution here:


# =============================================================================
#                    YOU HAVE REACHED THE END OF THIS GUIDE!
#
#  Well done for making it this far. Programming is a skill built over time.
#  The more you practice, the more natural it will feel.
#
#  Remember:
#  - It is OKAY to make mistakes. Every error teaches you something.
#  - Google is your best friend. Even professional programmers search online.
#  - Keep experimenting. Change the examples. Break things. Fix them.
#
#  NEXT TOPICS TO EXPLORE (in your next session):
#  - Arithmetic operators (+ - * / // % **)
#  - Comparison operators (== != > < >= <=)
#  - If / Elif / Else conditions
#  - Loops (for and while)
#
#                        Happy Coding! You've got this.
# =============================================================================
