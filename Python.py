# Variables and dynamic typing
name = "Python"           # String
version = 3.12            # Integer
pi = 3.14159              # Float
is_active = True          # Boolean
nothing = None            # NoneType

# Multiple assignment
x, y, z = 1, 2, 3

# List operations
fruits = ["apple", "banana", "cherry"]
fruits.append("date")
fruits.insert(1, "apricot")
last = fruits.pop()
first_three = fruits[:3]

# Dictionary operations
config = {"host": "localhost", "port": 8080, "debug": True}
config["timeout"] = 30
host = config.get("host", "default")
keys = list(config.keys())
values = list(config.values())

# String formatting (f-strings)
user = "Alice"
age = 30
greeting = f"Hello, {user}! You are {age} years old."

# Conditional logic
score = 85
if score >= 90:
    grade = "A"
elif score >= 80:
    grade = "B"
elif score >= 70:
    grade = "C"
else:
    grade = "F"

# Looping constructs
for i in range(5):
    print(f"Iteration {i}")

# While loop with else
count = 0
while count < 3:
    print(count)
    count += 1
else:
    print("Loop completed normally")

# List comprehension
squares = [x**2 for x in range(10) if x % 2 == 0]

# Dictionary comprehension
word_lengths = {word: len(word) for word in ["apple", "banana", "cherry"]}

# Generator expression
sum_of_squares = sum(x**2 for x in range(1000000))

# Function definition with type hints
def calculate_area(length: float, width: float) -> float:
    """Calculate the area of a rectangle."""
    return length * width

# Function with default and variadic arguments
def greet(name: str, greeting: str = "Hello", *titles: str, **metadata: str) -> str:
    title_str = " ".join(titles)
    return f"{greeting}, {title_str} {name}!"

# Lambda functions
multiply = lambda x, y: x * y
sorted_by_length = sorted(["apple", "pie", "banana"], key=lambda s: len(s))

# Class definition
class Circle:
    """A class representing a circle."""
    
    pi = 3.14159  # Class variable
    
    def __init__(self, radius: float):
        self.radius = radius  # Instance variable
    
    def area(self) -> float:
        return self.pi * self.radius ** 2
    
    def circumference(self) -> float:
        return 2 * self.pi * self.radius
    
    def __str__(self) -> str:
        return f"Circle(radius={self.radius})"
    
    def __repr__(self) -> str:
        return f"Circle({self.radius})"

# Inheritance
class Cylinder(Circle):
    def __init__(self, radius: float, height: float):
        super().__init__(radius)
        self.height = height
    
    def volume(self) -> float:
        return self.area() * self.height

# Decorator
def timer(func):
    import time
    import functools
    
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        elapsed = time.time() - start
        print(f"{func.__name__} took {elapsed:.4f} seconds")
        return result
    return wrapper

@timer
def slow_function():
    import time
    time.sleep(1)
    return "Done"

# Context manager
class DatabaseConnection:
    def __init__(self, connection_string: str):
        self.connection_string = connection_string
    
    def __enter__(self):
        print(f"Connecting to {self.connection_string}")
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        print("Closing connection")
        return False

# Using context manager
with DatabaseConnection("postgresql://localhost/db") as conn:
    print("Executing queries...")

# Exception handling
def safe_divide(a: float, b: float) -> float:
    try:
        result = a / b
    except ZeroDivisionError:
        print("Cannot divide by zero!")
        return float('inf')
    except TypeError as e:
        print(f"Invalid types: {e}")
        return None
    else:
        print("Division successful")
        return result
    finally:
        print("Cleanup complete")

# Async/await (Python 3.5+)
import asyncio

async def fetch_data(url: str) -> str:
    await asyncio.sleep(1)  # Simulate network delay
    return f"Data from {url}"

async def main():
    urls = ["http://api1.com", "http://api2.com", "http://api3.com"]
    tasks = [fetch_data(url) for url in urls]
    results = await asyncio.gather(*tasks)
    for result in results:
        print(result)

# Running async code
# asyncio.run(main())

# Pattern matching (Python 3.10+)
def handle_command(command: str):
    match command.split():
        case ["quit"]:
            return "Exiting..."
        case ["load", filename]:
            return f"Loading {filename}"
        case ["save", filename, *options]:
            return f"Saving {filename} with options {options}"
        case _:
            return "Unknown command"

# Dataclasses (Python 3.7+)
from dataclasses import dataclass, field
from typing import List

@dataclass
class InventoryItem:
    name: str
    unit_price: float
    quantity: int = 0
    tags: List[str] = field(default_factory=list)
    
    def total_cost(self) -> float:
        return self.unit_price * self.quantity
