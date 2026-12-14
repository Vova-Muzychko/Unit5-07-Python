#!/usr/bin/env python3
#
# Created by: VovaM
# Created on: December 14, 2026
# This program generates 10 random numbers, puts them in a list,
# and calculates the average using a loop.

import random

# Constants
MAX_ARRAY_SIZE = 10


def main():
    # Declare the list and variable for the sum
    list_of_int = []
    total_sum = 0

    # Generate 10 random numbers and print them
    for _ in range(MAX_ARRAY_SIZE):
        random_num = random.randint(1, 100)
        list_of_int.append(random_num)
        print(f"Random number added: {random_num}")

    # Calculate the average using a loop
    for number in list_of_int:
        total_sum += number

    average = total_sum / MAX_ARRAY_SIZE

    print("\nCalculations complete.")
    print(f"The average is: {average}")


if __name__ == "__main__":
    main()
