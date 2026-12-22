def reverse_recursive(text):
    if len(text) <= 1:
        return text
    return reverse_recursive(text[1:]) + text[0]

user_input = input("Enter a string: ")
print("Reversed string:", reverse_recursive(user_input))