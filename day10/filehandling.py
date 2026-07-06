# File handling: process of manipulating file programmatically

# 1. open the file
#    open(file_path, mode)
#    f=open(file_path, mode)

# 2. close the file
#    f.close()

# 3. read / (r):  read the contents in the file, a file must exist in the path
#    f= open(file_path, mode)
f = open("random.txt",'r')
a = f.read()
f.close()
print(a)

# 4. write / (w): new lines/ data replaces the old contents, replaces previous file's contents
# if file doesnt exist then it creates new file
f=open("random.txt","w")
f.write("HELLOOOOO")
f.close()

# 5. append / (a): new lines are added to the end of file, if file dosent exist then a new file is created
f = open("random.txt","a")
f.write(" BYEEE")
f.close()


