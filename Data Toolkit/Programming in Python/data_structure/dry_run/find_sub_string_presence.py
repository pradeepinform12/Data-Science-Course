#1.write a program Find Sub string Presence in a String
def find_sub_string_presence(main_string, sub_string):
    if sub_string in main_string:
        return True
    else:
        return False

main_string = 'write a program Find Sub string Presence in a String'
sub_string = 'python'
if find_sub_string_presence(main_string, sub_string):
    print(f'Yes sub string {sub_string} in main string')
else:
    print(f'No sub string {sub_string} is not in main string ')