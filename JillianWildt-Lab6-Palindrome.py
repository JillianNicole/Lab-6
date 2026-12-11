# Name: Jillian Wildt
# Lab 6 - Palindrome
# Description: Checks whether a word is a palindrome.

def isPalindrome(text):
    left = 0
    right = len(text) - 1

    # Compares letters from both ends of the word.
    while left < right:
        if text[left] != text[right]:
            return False
        # Moves both positions toward the middle of the word.
        left += 1
        right -= 1

    return True

def main():
    again = "yes"
    while again == "yes":
        text = input("Enter a word: ").lower()
        result = isPalindrome(text)
        if result == True:
            print("The word is a palindrome.")
        else:
            print("The word is not a palindrome.")
        answer = input("Do you want to run again? (yes/no): ").lower()
        again = answer

main()
