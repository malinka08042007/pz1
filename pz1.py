'''#Задание 1
print('Hello')
#Задание 2
name=input()
print ('Hello', name)
#Задание 3
first=int(input())
second=int(input())
print(first+second)
#Задание 4
first=int(input())
second=int(input())
print(first+second,first-second,first*second,first/second,first//second,first**second)
#Задание 5
a=int(input())
if a%2==0:
    print('четное')
else:
    print('нечетное')
#Задание 6
b=int(input())
if b<0:
    print('отрицательное')
elif b>0:
    print('положительное')
else:
     print('0')
#Задание 7
c=int(input())
for i in range(11):
    print(c,'*',i,'=',c*i)
#Задание 8
d=int(input()) 
result=1
for i in range(1,d+1):
    result=result*i
print(result)
#задание 9
n = int(input())
if n < 2:
    print("Не простое")
else:
    is_prime = True
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            is_prime = False
            break
    print("Простое" if is_prime else "Составное")'''
#задание 10
l=int(input())
m=int(input())
w=int(input())
if l>m>w:
    print('Наибольшее:',l,'Наименьшее:',w)
elif l>w>m:
    print('Наибольшее:',l,'Наименьшее:',m)
elif w>l>m:
     print('Наибольшее:',w,'Наименьшее:',m)
elif w>m>l:
     print('Наибольшее:',w,'Наименьшее:',l)
elif m>l>w:
     print('Наибольшее:',m,'Наименьшее:',w)
else:
      print('Наибольшее:',m,'Наименьшее:',l)