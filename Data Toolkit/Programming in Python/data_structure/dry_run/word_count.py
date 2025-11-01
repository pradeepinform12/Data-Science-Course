def word_count(lst):
    #lst_split = lst.split()
    word_count = 0
    for word in lst:
        if word != ' ':
            word_count += 1
    return word_count

string = 'write a program how to Multiply All Numbers in the List'
print(word_count(string))