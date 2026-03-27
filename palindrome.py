def is_palindrome(word):
  word = word.lower()
  return word == word[::-1]

def main():
  userInput = input("Enter a WORD to be tested as a palindrome:")
  if is_palindrome(userInput):
    print(userInput + " is a palindrome!")
  else:
    print(userInput + " is NOT a palindrome!")

if __name__ == "__main__":
    main()
