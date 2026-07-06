# LOOP: EXECUTE A BLOCK OF CODE MULTIPLE TIMES

# while: conditional loop(True, False)
# while loop block is executed until the condition is met
# if the condition is True, while block is executed
# if condition is False, then program is terminated
# while <condition>:
#   statement


a = 5
b = 0
while a > b:
    print("A is greater than B.")
    b+=1
print("While loop ended")
    

# # break: terminate the loop
# # if a is 3 then end the loop
a = 5
b = 0
while a > b:
    print("A is greater than B.")
    if b==3:
        break
    b+=1
print("While loop ended")

# continue: Skips the current iteration
# if b == 3 then skip and start new iteration
a = 5
b = 0
while a > b:
    b+=1
    if b==3:
        continue
    print("A is greater than B.",b)
print("While loop ended")
