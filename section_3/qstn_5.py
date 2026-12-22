def word_frequency(text):
    words = text.lower().split()
    freq ={}
    for word in words:
        freq[word] = freq.get(word,0)+1
    return freq

sentence= input("Enter the text:")
print(word_frequency(sentence))