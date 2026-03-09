#print no 1 to 10 whith while  loop 
i = 1

while i <= 10:
    print(i)
    i=i+1
    

#for loop 
for a in range(11):
    print(a)

# multiplicaation table
num=int(input("enter a no "))
for i in range (1,11):
    print(num,"*",i,"=",num*i)

#sun of natural no
n=int(input("enter a no "))
 
total=0

for i in range(1,n+1):
    total=total+i
    print(total)

#factorial
num=int(input("enter a no"))
fact=1
for i in range(1,num+1):
    fact=fact*i
print(fact)
text=input("enter a string")
print(text[::-1])
#count 
name=input("enter a  name")
count=0

for i in name:
    if i in 'nancyyadav':
        count=count+1
print(count)

#palindrone 
text=input("enter a text")

if text==text[::-1]:
    print("palidrone")
else:
    print("not palindrone")