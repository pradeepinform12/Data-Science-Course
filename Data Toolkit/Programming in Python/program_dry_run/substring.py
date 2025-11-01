#1.write a program Find Sub string Presence in a String
def is_present_string(main_string, sub_string):
    if sub_string in main_string:
        return True
    else:
        return False

main_string = 'Python Program to Find Armstrong Number in an Interval'
sub_string = 'Interval'
if is_present_string(main_string,sub_string):
    print(f'sub_string {sub_string} is present in main string')
else:
    print(f'sub_string {sub_string} is not present in main string')



# star partten 
def star_pattern(num):
    for i in range(1, num+1):
        for j in range(1, i+1):
            print("*", end=" ")
        print()

num = 5
star_pattern(num)