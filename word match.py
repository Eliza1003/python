# first and last character of words match
def match_words(words):
    ctr = 0
    lst = []
    for word in words:
        if len(word) > 1 and word[0] == word[-1]:
            ctr += 1
            lst.append(word)

    print("List of word with first and last charcater same\n", lst)
    return ctr

count = match_words(['ela', 'abc', '1231', 'ele'])
print("Number of words having first and last charcter same:", count)