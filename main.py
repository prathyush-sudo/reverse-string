# Python program to reverse a string
string_1 = str(input("Enter the first string: "))
string_2 = ('')
# Reversing the string using a for loop
for i in string_1:
    string_2 = i + string_2
print("\nThe original string is",string_1)
print("The reversed string is",string_2)
