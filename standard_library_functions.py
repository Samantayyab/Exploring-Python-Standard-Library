import math
import random
import datetime
import os

def math_functions():
    print(math.sqrt(16))
    print(math.ceil(3.2))
    print(math.floor(3.9))

def random_functions():
    print(random.randint(1, 10))
    print(random.choice(["apple", "banana", "cherry"]))

def datetime_functions():
    now = datetime.datetime.now()
    print("Current time:", now)
    print("Year:", now.year)
    print("Month:", now.month)

def os_functions():
    print(os.getcwd())



