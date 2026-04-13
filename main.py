number=int(input("Enter the number"))
num=str(number)
i=len(num)-1
g=""
while(i>=0):
    g=g+num[i]
    i=i-1
print(g)
if int(g)==number:
    print("It is a palindrome")
else:
    print("Nope.Not a palindrome.") 