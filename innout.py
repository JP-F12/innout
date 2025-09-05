'''
Notes: This is an example of a documentation string.
This is so me and my partner knows what this program does in the future.
August 26th, 2025. My partner Pena 
This is an example of input
Simple and on to a list
'''
import random
#variables
user_number = 0

print("You're beautiful")
InputList = [] #This is where the user's data will go
#input for allowing the user to tell us how many users we're having
user_number = int(input("Please state the number of users: "))
for i in range(user_number):
    namelen = input("Hello user, please enter your name: ")
    limit= 8
    variable= namelen[:limit]
    comp_no = int(input("Please enter your computer number: "))
   # Appending with a list, so we could organize name and number
    InputList.append([variable, comp_no])
#Formatting loop to present output in a user-friendly way
print("----------------------------")
print("|    {:8} | {:10} |".format("Name", "Comp. #"))
print("----------------------------")
for data in InputList:
    variable = data[0]
    comp_no = data[1]
    variable, comp_no = data
    #print("|",variable,"|", comp_no ,"{:>8}".format("|"))
    print("|    {:8} | PC-{:<7} |".format(variable,comp_no))
print("----------------------------")







