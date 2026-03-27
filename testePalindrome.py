
from palindrome import is_palindrome

words = ["arara", "casa", "radar", "Aba"]

# Uma linha faz o loop e o teste
results = {w: is_palindrome(w) for w in words}

print(results)