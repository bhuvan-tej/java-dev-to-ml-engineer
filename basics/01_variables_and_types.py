# ============================================================
# VARIABLES & DATA TYPES
# Java vs Python comparison — as a Java dev you'll get this fast
# ============================================================

# JAVA:  int age = 25;
# PYTHON: No type declaration needed! Python figures it out.
name = "Pluto"          # str  (like String in Java)
age = 25                # int  (like int in Java)
salary = 85000.50       # float (like double in Java)
is_employed = True      # bool (like boolean in Java — note capital T)

# Check what type Python assigned automatically
print(type(name))        # <class 'str'>
print(type(age))         # <class 'int'>
print(type(salary))      # <class 'float'>
print(type(is_employed)) # <class 'bool'>

# -----------------------------------------------
# F-STRINGS — cleanest way to format strings
# Java equivalent: String.format("Name: %s", name)
# -----------------------------------------------
print(f"Name: {name}, Age: {age}, Salary: {salary}")

# -----------------------------------------------
# MULTIPLE ASSIGNMENT — not possible in Java
# -----------------------------------------------
x = y = z = 100         # all three get value 100
print(x, y, z)          # 100 100 100

# -----------------------------------------------
# VARIABLE SWAP — Java needs a temp variable, Python doesn't!
# Java: int temp = a; a = b; b = temp;
# Python:
# -----------------------------------------------
a, b = 10, 20
a, b = b, a             # swap in one line!
print(f"a={a}, b={b}")  # a=20, b=10