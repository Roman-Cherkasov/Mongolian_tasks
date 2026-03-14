import sympy as sp

# Step 1: Define symbols
x = sp.symbols("x")

# Step 2: Create the expression and equation
expression = x**2 + 5*x + 6
equation = sp.Eq(expression, 0)
print(f"The equation is: {equation}")

# Step 3: Solve the equation
solution = sp.solveset(equation, x)
print(f"The solutions are: {solution}")