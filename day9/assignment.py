# 1. Review system, the stars typically represent the different levels of satisfaction.
# Start by creating a rating variable and set it equal to a decimal number.
# Make a rating system using an if/elif/else statement:
# rating greater than 4.5, print 'Extraordinary'
# rating greater than 4, print 'Excellent'
# rating greater than 3, print 'Good'
# rating greater than 2, print 'Fair'
# Everything else, print 'Poor'
score=float(input("Enter the rating score out of 5: "))
try:
    def review(score):    
        if score >=4.5 and score <=5.0:
            print("EXTRAORDINARY")
        elif score >= 4 and score <4.5:
            print("EXCELLENT")
        elif score >= 3 and score <4:
            print("GOOD")
        elif score >= 2 and score <3:
            print("FAIR")
        else:
            print("POOR")
except ValueError:
    print("Value Error")

review(score)
    
    
# 2. Use the random module to create a number from 0 to 5.
# Then use an if/elif/else statement to print out one of these six random facts:
# 0 - 'Flamingos turn pink from eating shrimp.'
# 1 - 'The only food that doesn\'t spoil is honey.'
# 2 - 'Shrimp can only swim backwards.'
# 3 - 'A taste bud\'s life span is about 10 days.'
# 4 - 'It is impossible to sneeze while sleeping.'
# 5 - 'It is illegal to sing off-key in North Carolina.'

mylist=[0,1,2,3,4,5]
choice=int(input("Enter any choice from 0-5: "))
try:
    def facts(choice):
        if choice==0:
            print("Flamingos turn pink from eating shrimp.")
        elif choice==1:
            print('The only food that doesn\'t spoil is honey.')
        elif choice==2:
            print('Shrimp can only swim backwards.')
        elif choice==3:
            print('A taste bud\'s life span is about 10 days.')
        elif choice==4:
            print('It is impossible to sneeze while sleeping.')
        elif choice==5:
            print('It is illegal to sing off-key in North Carolina.')
except ValueError:
    print("Vlaue error")
    
facts(choice)


# 3. Instructions
# four seasons in the year — winter, spring, summer, or fall
# Ask the user the month number using the input() function.
# Check for the four seasons using an if/elif/else statement and logical operators:
# month is 1, 2, 3, print 'Winter'
# month is 4, 5, 6, print 'Spring'
# month is 7, 8, 9, print 'Summer'
# month is 10, 11, 12, print 'Autumn'
# Everything else is 'Invalid'

try:
    monthNum=int(input("Enter the number between 1-12: "))
    def season(monthNum):
        if monthNum == 1 or monthNum ==2 or monthNum ==3:
            print("Winter")
        elif monthNum == 4 or monthNum ==5 or monthNum ==6:
            print("Spring")
        elif monthNum == 7 or monthNum ==8 or monthNum ==9:
            print("Summer")
        elif monthNum == 10 or monthNum ==11 or monthNum ==12:
            print("Autumn")
        else:
            print("Invalid. Enter correct number")
except ValueError:
    print("Vlaue Error")

season(monthNum)
            


# 4. Create a weight conversion program that:
# Asks the user what their Earth weight is (as a float).
# Asks the user for a planet number (as an int).
# Then, use an if/elif/else statement to calculate the user's weight on the destination planet.
# To calculate the user's weight:
# destination weight=Earth weight × relative gravity
# Number	Planet	Relative Gravity
# 1	Mercury	0.38
# 2	Venus	0.91
# 3	Mars	0.38
# 4	Jupiter	2.53
# 5	Saturn	1.07
# 6	Uranus	0.89
# 7	Neptune	1.14
# If the user enters a planet number outside of 1 - 7, print a message that says 'Invalid planet number'.
try:
    eWeight=float(input("Enter your Earth weight: "))
    plaNum=int(input("Enter the number of desired planet from 1-7: "))
    def weight(plaNum):
        if plaNum == 1:
            return eWeight*0.38
        elif plaNum==2:
            return eWeight*0.91
        elif plaNum==3:
            return eWeight*0.38
        elif plaNum==4:
            return eWeight*2.53
        elif plaNum==5:
            return eWeight*1.07
        elif plaNum==6:
            return eWeight*0.89
        elif plaNum==7:
            return eWeight*1.14
        else:
            print("Invalid Input")
except ValueError:
    print("Value Error")
print(f"You weight in that planet will be {weight(plaNum)}.")


# 6. a countdown from 10 to 1.
# Use a for loop that counts down by using the "step" value in range().
# Inside the loop, print the numbers from 10 to 1, each on its own line.
# When the loop finishes the countdown, print this exact string.

def countdown():
    for i in range(10,0,-1):
        print(i)
countdown()
print("Countdown ended")


# 7. Suppose we have a pair of dice.
# First, use the random module to “roll” the two dice.
# Each die (named die1 and die2) should have an integer value from 1 to 6.
# Store the sum of the two random values in variable named total.
# Using a while loop, check if total is 2. If it isn't, print the string 'Nope' and keep "rerolling" the dice.
# Let the loop run until the total is 2, then print 'Snake eyes!  

import random
total = 0
def game():
    global total
    die1 = random.randint(1, 6)
    die2 = random.randint(1, 6)
    total = die1 + die2
    while total != 2:
        print("Nope. Keep rolling")
        die1 = random.randint(1, 6)
        die2 = random.randint(1, 6)
        total = die1 + die2
    print("Snake eyes!")

game()  
    
    
# For loop
# 8. Find the sum of numbers from 1 to 100 

def sum(*args):
    total=0
    for i in args:
        total+=i
    print(total)
sum(*range(1,101))

# 9. Find the sum of even numbers from 1 to 50

def sum():
    total=0
    for i in range(0,51,2):
        total+=i
    print(total)
sum()

# 10. Find the sum of odd numbers from 1 to 50

def sum():
    total=0
    for i in range(1,51,2):
        total+=i
    print(total)
sum()

# 11.  create a list of numbers. Find sum of all numbers in the list

my_list=[1,2,3,4,5,6,7,8]
def sum():
    total=0
    for i in my_list:
        total+=i
    print(total)
sum()


# 12. define a word and print out each character

def spell(word):
    #word=input("Enter any word: ")
    for i in word:
        print(i)
spell("hello")
print("-------")
spell("Apple")
print("-------")


# 13.  create a list of numbers. find the largest number

def largest(my_list):
    a=my_list[0]
    for i in my_list:
        if i>a:
            a=i
    print(f"The greatest number is {a}")
largest([1,2,3])
largest([17,23,30])

# 14. create a list of numbers and count how many even numbers exist

def counteven(my_list):
    a=0
    for i in my_list:
        if i%2==0:
            a+=1
    print(f"The total number of even numbers in this list is {a}")
counteven([1,2,3,4,5])
counteven([1,3,4])
counteven([1,2,3,4,5,6,7,8])
