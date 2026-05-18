#tap1
'''a=int(input())
x=int(input())
quvvet=1
for i in range(x):
    quvvet*=a
print(quvvet)'''
#tap2
'''faktorial=1
a=int(input())
for i in range(1,a+1):
    faktorial*=i
print(faktorial)'''
#tap3
'''for i in range(1,51):
    if i%2==0:
        print(i)'''
#tap4
'''cem=0
n=int(input())
for i in range(1,n+1):
    cem+=i
print(cem)'''
#tap5
'''x=int(input())
n=int(input())
cem=0
for i in range(n+1):
    if i%2==0:       
        cem+=x**i
    else:
        cem-=x**i
print(cem)'''
#tap6
"""for i in range(100,0,-1):
    print(i)"""
#tap7
'''for i in range(0,11):
    print(i,i**2)'''
#tap8
'''cem=0
hasil=1
for i in range(0,11):
    if i%2==0:
        cem+=i
    else:
        hasil*=i
print(cem,hasil)'''
#tap9
'''a=int(input())
b=int(input())
c=int(input())
for i in range(a,b+1):
    if i%c==0:
        print(i)'''
#tap10
'''a=int(input())
b=int(input())
cut_count=0
tek_count=0
for i in range(a,b+1):
    if i%2==0:
        cut_count+=1
    else:
        tek_count+=1
print(cut_count,tek_count)'''
#tap11
"""from random import*
for i in range(10):
    x=randint(1,100)
    if x%2==0:
        print(x,"cut")
    else:
        print(x,"tek")"""
#tap12
'''a=int(input())
b=int(input())
for i in range(a,b+1):
    hasil=i*i
    print(f"{i}*{i}={hasil}")'''
#tap13
'''a=int(input())
b=int(input())
cem=0
for i in range(1,a+1):
    cem+=b
print(cem)'''
#tap14
'''pi=3
for i in range(1,16):
    k=i*2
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
while a!=b:
    if a>b:
        a=a-b
    else:
        b=b-a
if a==b:
    a==b
print(a)'''
#alternativ
'''a=int(input())
b=int(input())
ebob=0
if a<b:
    for i in range(1,a+1):
        if a%i==0 and b%i==0:
            ebob=i
elif a>b:
    for i in range(1,b+1):
        if a%i==0 and b%i==0:
            ebob=i
elif a==b:
    ebob=a
print(ebob)'''
#tap17
'''a=int(input())
b=int(input())
for i in range(a,b+1):
    count=0
    for j in range(1,i+1):
        if i%j==0:
            count+=1
    if count==2:
        print(i,"sade")'''
#tap18
'''count=0
for i in range(13):
    for j in range(11):
        for k in range(9):
            if i*15+j*17+k*9==185:
                count+=1
print(count)'''
#tap4
'''for i in range(5,11):
    if i==7 or i==9:
        continue
    print(i)'''
#tap12
'''b=int(input())
for i in range(b+1):
    count=0
    for j in range(1,i+1):
        if i%j==0:
            count+=1
    if count==2 and b%i==0:
        print(i)'''
#week3
#tap1
'''from random import*
for i in range(5):
    for j in range(10):
        x=randint(1,50)
        print(x,end=" ")
    print()'''
#tap2
'''from random import*
for i in range(5):
    maxx=float('-inf')
    minn=float("inf")
    for j in range(10):
        x=randint(1,100)
        copy1=x
        copy2=x
        print(x,end=" ")
        if copy1>maxx:
            maxx=copy1
        if copy2<minn:
            minn=copy2
    print(f"maxx{maxx},minn{minn}")'''
#tap3
"""from random import*
for i in range(5):
    cem=0
    for j in range(10):
        x=randint(1,100)
        print(x,end=" ")
        cem+=x
    print(f"cem{cem}")"""
#tap4
"""from random import*
for i in range(5):
    cem=0
    for j in range(10):
        x=randint(1,100)
        print(x,end=" ")
        cem+=x
        orta=cem/10
    print(f"orta{orta}")"""
#tap5
"""say=0
for i in range(21):
    for j in range(15):
        if i*5+7*j==100:
            say+=1
print(say)"""
#tap6
'''count=0
for x in range(65):
    for y in range(33):
        for z in range(17):
            for i in range(9):
                if x*8+y*16+z*32+64*i==512:
                    count+=1
print(count)'''
#tap8
"""cem1=0
cem2=0
for i in range(1000,1500):
    cem1=0
    cem2=0
    for j in i:
        if j%2==0:
            cem1+=j
        else:
            cem2+=j
    if cem1==cem2:
        print(i)"""










        
        
        
            
        
    
    


        
        
            

    

