def every_word_count(lst):
    count= {i : len(i) for i in lst}
    return count

string = 'Hello','World','ProgramProgramProgram','Python'
word_count = every_word_count(string)
print(word_count)
