#!/usr/bin/python3
import random
number = random.randint(-10000, 10000)
if number >= 0:
    last = number % 10
else:
    last = -(-number % 10)
text = "Last digit of {} is {} and is".format(number, last)
if last > 5:
    print("{} greater than 5".format(text))
elif last == 0:
    print("{} 0".format(text))
else:
    print("{} less than 6 and not 0".format(text))
