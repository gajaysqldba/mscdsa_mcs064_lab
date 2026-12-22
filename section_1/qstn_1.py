def count_string():
    string = input("Enter a string: ")
    characters = len(string)
    words = len(string.split())
    blanks = string.count(' ')
    return f" No_of_characters: {characters}, No_of_words: {words}, No_of_blanks: {blanks}"

print(count_string())
