#tap1
'''x=int(input())
a=float(input())
hasil=1
for i in range(1,x+1):
    hasil*=a
print(hasil)'''
#tap2
'''a=int(input())
faktorial=1
for i in range(1,a+1):
    faktorial*=i
print(faktorial)'''
#tap3
'''for i in range(1,51):
    if i%2==0:
        print(i)'''
#tap4
'''n=int(input())
cem=0
for i in range(1,n+1):
    cem+=i
print(cem)'''
#TAP5
'''n=int(input())
x=int(input())
cem=0
for i in range(n+1):
    if i%2==0:       
        cem+=x**i
    else:
        cem-=x**i
print(cem)'''
#tap6
'''n=int(input())
for i in range(n,0,-1):
    print(i)'''
#tap7
'''x=int(input())
hasil=1
for i in range(0,x+1):
    hasil=i**2
    print(hasil)'''
#tap8
'''x=int(input())
cem=0
hasil=1
for i in range(x+1):
    if i%2==0:
        cem+=i
    else:
        hasil*=i
print(cem)
print(hasil)'''
#tap9
'''a=int(input())
b=int(input())
c=int(input())
for i in range(a,b+1):
    if i%c==0:
        print(i)'''
#tap10
'''count_cem=0
count_tek=0
a=int(input())
b=int(input())
for i in range(a,b+1):
    if i%2==0:
        count_cem+=1
    else:
        count_tek+=1
print(count_cem)
print(count_tek)'''
#tap11
'''from random import*
for i in range(10):
    x=randint(1,100)
    if x%2==0:
        print(f"{x} cutdur")
    else:
        print(f"{x} tekdir")'''
#tap12
'''a=int(input())
b=int(input())
hasil=1
for i in range(a,b+1):
    hasil=i*i
    print(f"{i}*{i}={hasil}")'''
#tap13
'''a=int(input())
b=int(input())
cem=0
for i in range(a):
    cem+=b
print(cem)'''
#tap14
'''pi=3
for i in range(1,16):
    k=2*i
    kesr=4/(k*(k+1)*(k+2))
    if i%2==1:
        pi+=kesr
    else:
       pi-=kesr 
print(pi)'''
#tap15
'''for i in range(10000,100000):
    if i%133==125 and i%134==111:
        print(i)'''
#tap16
'''a=int(input())
b=int(input())
for i in range(1,b+1):
    if a%i==0 and b%i==0:
        ebob=i
print(ebob)'''
#alternativ
'''a=int(input())
b=int(input())
while a!=b:
    if a>b:
        a=a-b
    else:
        b=b-a
print(a)'''
#tap17
'''a=int(input())
b=int(input())
#i+1 olanda butun ededler ozune bolunur deye islemir
#sadedir olmasa eded dovr edir
for i in range(a,b+1):
    if i<2:
        continue
    sadedir=True
    for j in range(2,i):
        if i%j==0:
            sadedir=False
            break
    if sadedir:           
        print(i, end=" ")'''
#tap18
'''count=0
#185 icinde 15 12 defe yerlesir deye 13 yazdiq o biriler hemcinin
for x in range(13):
    for y in range(11):
        for z in range(9):
            if 15*x+17*y+21*z==185:
                count+=1
print(count)'''
            


        
