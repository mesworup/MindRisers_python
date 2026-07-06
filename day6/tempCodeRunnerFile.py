x=("1","15","6","13","18","9")
# find the greatest and print
# find the smallest and print
y=[int(i) for i in x]
g=y[0]
s=y[0]
for i in y:
    if i>g:
        g=i
    if i<s:
        s=i
print(g)
print(s)