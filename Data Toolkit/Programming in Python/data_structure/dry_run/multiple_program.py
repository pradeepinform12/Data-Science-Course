#1.write a program Find Sub string Presence in a String
#2.write a program How To Find Length of a List | Number of Elements in a List
#3.write a program How To Swap First & Last Elements of a List
#4.write a program  How To Swap Any 2 Elements of a List
#5.write a program How To Remove Nth occurrence of the word from a List
#6.write a program How To Search an Element in a List
#7.write a program  How To Reverse a List
#8.write a program how to Count Occurrences of an element in a List
#9.write a program how to Multiply All Numbers in the List
#10.write a program how to Find 2nd Largest Number in a List
#11.write a program how to Find Smallest & Largest Numbers in a List
#12.write a program  patten  using for loop
#13.write a program Find Duplicate Elements in Array
#14.write a program Check Given String is Prime Or Not
#15.write a program Print Even Odd Numbers from an Array
#16.write a program Find Sum of Elements in the List
#17.write a program Factorial of a Number
#18.write a program How To Reverse Words in a String
#19.write a program minimum number and  maximum number in List
#20.write a program count words of string
#21.write a program find a missing number in List
#22.write a program fabonacci serise
#23.write a program Check String is Palindrome or Not
#24.write a program reverse string
#25.write a program num reverse of number
#26.write a program Swap Two Numbers without third variable
#27.Write a Python program to remove duplicates from a List.
#28.How do you replace a substring in a string?
#29.Python Count Lower Case, Upper Case, Digit and Special Characters in String 
#30.program to check Is a Number Positive Negative or Zero? | Python Programs
#31.Python Program to Check If the Number is Armstrong or Not?
#32.Python Program to Find Armstrong Number in an Interval
#39.Python Program to Find the Factors of a Number
#40.Python Program to Make a Simple Calculator
#41.Python Program to Print all Prime Numbers in an Interval
def calc_largest(arr):  
    second_largest = arr[0]  
    largest_value = arr[0]  
    for i in range(len(arr)):  
        if arr[i] > largest_value:  
            largest_value = arr[i]  
  
    for i in range(len(arr)):  
        if arr[i] > second_largest and arr[i] != largest_value:  
            second_largest = arr[i]  
  
    return second_largest  
print(calc_largest([20, 30, 40,55, 25, 10]))  