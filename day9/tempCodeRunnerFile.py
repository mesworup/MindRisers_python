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