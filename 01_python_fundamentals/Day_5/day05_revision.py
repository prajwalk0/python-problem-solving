# ============================================================
# DAY 05 - PYTHON REVISION
# Topics: String manipulation, Truthiness, None and Conditions
# ============================================================


# ------------------------------------------------------------
# 1. Understanding strip()
# ------------------------------------------------------------

# strip() removes leading and trailing whitespace,
# including spaces, tabs and newline characters.
# It returns a string without modifying the original string.

a = "  Python  "
b = "   "
c = ""
d = "\t  Hello World  \n"

print(a.strip())  # "Python"
print(b.strip())  # ""
print(c.strip())  # ""
print(d.strip())  # "Hello World"

# All results are still strings.

print(type(a.strip()))  # <class 'str'>
print(type(b.strip()))  # <class 'str'>
print(type(c.strip()))  # <class 'str'>

# strip() does not remove internal whitespace.

text = "  Hello   World  "
print(text.strip())  # "Hello   World"


# ------------------------------------------------------------
# 2. Understanding string length
# ------------------------------------------------------------

# Whitespace is also a character.

text = "   "

print(len(text))          # 3
print(len(text.strip()))  # 0

# Use repr() to make whitespace visible while debugging.

print(repr(text))          # '   '
print(repr(text.strip()))  # ''


# ------------------------------------------------------------
# 3. Truthy and falsy values
# ------------------------------------------------------------

# bool() evaluates the truthiness of a value.

# Strings
print(bool("Python"))  # True
print(bool("False"))   # True
print(bool("0"))       # True
print(bool("   "))     # True
print(bool(""))        # False

# Numbers
print(bool(10))   # True
print(bool(-5))   # True
print(bool(0))    # False
print(bool(0.0))  # False

# Collections
print(bool([]))           # False
print(bool([0]))          # True
print(bool({}))           # False
print(bool({"name": ""})) # True
print(bool(()))           # False

# Boolean and None
print(bool(True))   # True
print(bool(False))  # False
print(bool(None))   # False


# ------------------------------------------------------------
# 4. Combining bool() and strip()
# ------------------------------------------------------------

a = "  Python  "
b = "   "
c = ""

print(bool(a))  # True
print(bool(b))  # True
print(bool(c))  # False

print(bool(a.strip()))  # True
print(bool(b.strip()))  # False
print(bool(c.strip()))  # False

# Step-by-step evaluation:
#
# bool(b.strip())
# bool("   ".strip())
# bool("")
# False


# ------------------------------------------------------------
# 5. Understanding the not operator
# ------------------------------------------------------------

# not reverses the truthiness of a value.
# It always returns a Boolean value.

print(not True)      # False
print(not False)     # True
print(not "Python")  # False
print(not "")        # True
print(not "   ")     # False
print(not 0)         # True
print(not None)      # True
print(not [])        # True
print(not {})        # True


# ------------------------------------------------------------
# 6. Combining not and strip()
# ------------------------------------------------------------

text = "   "

print(not text)          # False
print(not text.strip())  # True

# Step-by-step evaluation:
#
# not text.strip()
# not "   ".strip()
# not ""
# not False
# True

# Practical application: detecting empty or whitespace-only text.

text = "  \t\n  "

if not text.strip():
    print("Text is empty or contains only whitespace.")
else:
    print("Text contains meaningful characters.")


# ------------------------------------------------------------
# 7. Understanding None
# ------------------------------------------------------------

# None is a special Python object commonly used to represent
# the absence of a value.

a = ""
b = "   "
c = None
d = 0

print(type(a))  # <class 'str'>
print(type(b))  # <class 'str'>
print(type(c))  # <class 'NoneType'>
print(type(d))  # <class 'int'>

print(a is None)          # False
print(b is None)          # False
print(c is None)          # True
print(d is None)          # False
print(b.strip() is None)  # False

# An empty string is still a string.
# An empty string is not None.

print("" == None)  # False
print(0 == None)   # False

# Prefer "is None" when checking for None.


# ------------------------------------------------------------
# 8. Difference between not and is None
# ------------------------------------------------------------

# not checks whether a value is falsy.
# is None checks specifically whether a value is None.

printed_page = 0

print(not printed_page)      # True
print(printed_page is None)  # False

printed_page = None

print(not printed_page)      # True
print(printed_page is None)  # True

printed_page = 10

print(not printed_page)      # False
print(printed_page is None)  # False

# Practical application: zero is a valid page number.

printed_page = 0

if printed_page is None:
    print("Missing printed page number.")
else:
    print("Valid printed page number:", printed_page)


# ------------------------------------------------------------
# 9. Short-circuit evaluation
# ------------------------------------------------------------

# AND:
# If the first operand is falsy, Python skips the second.

print(False and True)   # False
print(False and False)  # False
print(True and False)   # False
print(True and True)    # True

# OR:
# If the first operand is truthy, Python skips the second.

print(True or False)    # True
print(False or True)    # True
print(False or False)   # False

# Practical example

text = None

# Calling text.strip() directly would raise an AttributeError.
# The first condition prevents Python from evaluating it.

if text is not None and text.strip():
    print("Valid text")
else:
    print("Missing or empty text")


# ------------------------------------------------------------
# 10. Common mistakes
# ------------------------------------------------------------

text = "   "

# INCORRECT: Checking whether stripped text is None.
# strip() returns a string, even when the result is empty.

if text.strip() is None:
    print("Empty text")  # This will not execute.

# CORRECT: Checking whether stripped text is empty.

if not text.strip():
    print("Empty or whitespace-only text")


# INCORRECT: Using not when zero is a valid value.

page_number = 0

if not page_number:
    print("Missing page number")  # Incorrect classification.

# CORRECT: Explicitly checking for None.

if page_number is None:
    print("Missing page number")


# INCORRECT: Calling strip() on None.

text = None

# print(text.strip())
# AttributeError: 'NoneType' object has no attribute 'strip'

# CORRECT: Handle None before calling strip().

if text is None or not text.strip():
    print("Missing, empty or whitespace-only text")


# ------------------------------------------------------------
# 11. Revision exercise
# ------------------------------------------------------------

# Predict the output before running this section.

values = [
    "Python",
    "   ",
    "",
    0,
    10,
    -1,
    None,
    [],
    [0],
    {},
    {"name": ""}
]

for value in values:
    print(f"Value: {value!r}")
    print(f"Data type: {type(value).__name__}")
    print(f"Boolean value: {bool(value)}")
    print(f"not value: {not value}")
    print(f"is None: {value is None}")
    print("-" * 40)