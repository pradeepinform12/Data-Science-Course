
def graph(str_paragraph):
    new_paragraph = str_paragraph.lower().split()
    count = 0
    for letter in new_paragraph:
        if letter == 'a':
            count +=1
    return count
str_paragraph = '''A searching algorithm is the process by which we search for a specific item within a data set (like a 
list, array, or database). There are various types of searching algorithms, and they are chosen based 
on their performance and use.'''
p=graph(str_paragraph)
print(p)