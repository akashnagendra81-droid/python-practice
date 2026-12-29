#to check the mumber positive,negative or zero
a=-5
if a>0:
    print('postive')
elif a<0:
    print('negative')
else: 
    print('zero')
#sum of odd numbers
total=0
for n in range(1,100,2):
    print(n)
    total=total+n
print(total)
#factorial
num=5
factorial=1
for n in range(1,num+1):
    factorial=n*factorial
print(factorial) 
#counting the digits  
num=12345
num=str(num)
print(len(num)) 
#fibonacci number
a=1
b=2
n=7
print(a)
print(b)
c=[a,b]
for i in range(2,n):
    c.append(c[-1]+c[-2])
    print(c)    
#palindrome
number=str(123456)
if number==number[::-1]:
    print('it is a palindrome')
else: 
    print('it is not a palindrome')  
#prime number
number=2
if number>1:
    for i in range(2,number):
        i%number==0
        print('not a prime number')
        break
    else:
        print('prime number')
else :
    print('it is  a prime number') 
#sum of digits
n=187
sum=0
while n>0:
    r=n%10
    sum=sum+r
    n=n//10
print('sum is :',sum)
#armstong number
n=187
sum=0
while n>0:
    r=n%10
    sum=sum+r**2
    n=n//10
print('armstong numbre:',sum) 
#reverse of digits
n=187
rev=0
while n>0:
    r=n%10
    rev=rev*10+r
    n=n//10  
print('revese number:',rev)
#count even digits
n=24681
c=0
while n>0:
    r=n%10
    if r%2==0 :
      c+=1
    n=n//10
print('no of even digits:',c)
#squares of numbers
num=range(1,101)
for n in num:
    print(n**2)
#divisible by 3 and 5
num=1
if num%3==0 and num%5==0:
    print('it is divisible by both 3 and 5')
elif  num%3==0:
    print('it is divisible by 3')
elif num%5==0:
    print('it is divisible by 5')
else:
    print('it is not divisible')        
#largest digit
n=184
largest=0
while n>0:
    r=n%10
    if r>largest:
       largest=r
    n=n//10  
print(largest) 
#sum of odd digits
n=183
sum=0
while n>0:
    r=n%10
    if r%2!=0:
        sum=sum+r
    n=n//10
print('sum of odd digits',sum)  
#perfect square
n=35
while i*i<=n:
    if i*i==n:
        print('perfect square')
        break 
    i+=1  
else:
    print('it is not a perfect square')
#digit frequency
n=12233444587
d=4
count=0
while n>0:
    r=n%10
    if r==d:
        count+=1
    n=n//10
print(count)
#product of all digits
n=324
product=1
while n>0:
    r=n%10
    product=r*product
    n=n//10
print(product)

             



    