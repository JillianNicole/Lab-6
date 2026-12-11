# Name: Jillian Wildt
# Lab 6 - NumberCount
# Description: Counts numbers using the user's start, end, and step values.

def numberCount():
    start = int(input("Enter a start value: "))
    end = int(input("Enter an end value: "))
    step = int(input("Enter a step value: "))

    # Checks if the step is zero.
    if step == 0:
        print("Step cannot be zero.")
        return

    # Counts up or down without passing the end value.
    while (step > 0 and start <= end) or (step < 0 and start >= end):
        print(start)
        start += step

again = "yes"
while again == "yes":
    numberCount()
    again = input("Do you want to run again? (yes/no): ").lower()
