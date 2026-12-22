def remove_spaces():
    string = input("Enter a string:" )
    return " ".join(string.split())
print(remove_spaces())