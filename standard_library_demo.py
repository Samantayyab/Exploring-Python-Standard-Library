import math

print(math.sqrt(16))
print(math.ceil(3.4))
print(math.floor(3.9))

import random

print(random.randint(1,10))
print(random.choice(['apple', 'banana', 'cherry',]))

import datetime

now = datetime.datetime.now()
print("Current time:", now)

print("Year:", now.year)
print("Month:", now.month)

import os

print(os.getcwd())     # Show current working dictionary
# os.mkdir('new_folder') # Create new folder (optional test)

import csv

with open('data.csv', 'w', newline='') as file:
    writer = csv.writer(file)
    writer.writerow(['Name', 'Age'])
    writer.writerow(['Sana', '28'])
