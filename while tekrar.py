#tap1
'''x=4
while x>=4 and x<=9:
    x+=1
    if x==7 or x==9:
        continue
    print(x)'''
#tap2
'''cem=0
while True:
    x=int(input())
    if x!=0:
        cem+=x
    if x==0:
        print(cem)'''
#tap3
'''cem=0
say=0
while True:
    x=int(input())
    if x!=-1:
        cem+=x
        say+=1
    else:
        print(cem/say)'''
#tap4
'''x=int(input())
cem=0
while x>0:
    a=x%10
    cem+=a
    x//=10
print(cem)'''
#tap5
'''x=int(input())
copy=x
yekun=0
while x>0:
    a=x%10
    x//=10
    yekun=yekun*10+a
if yekun==copy:
    print('polindrom')
else:
    print('polindrom deyil')'''
#tap6
'''x=int(input())
reqem=[]
while x>0:
    a=x%10
    reqem+=[a]
    x//=10
def lenn(listt):
    c=0
    for i in listt:
        c+=1
    return c
##def lenn(n):
##    c=0
##    while n:
##        n=n//10
##        c+=1
##    return c
flaq=0
for i in range(lenn(reqem)-1):
    if reqem[i]==reqem[i+1]:
        flaq=1
        break
if flaq==1:
    print("qonsu reqemler var")
else:
    print("qonsu reqemler yoxdur")'''
#tap7
'''def lenn(n):
    c=0
    while n:
        n=n//10
        c+=1
    return c
for i in range(100,1000):
    copy=i
    cem=0
    while i>0:
        a=i%10
        cem+=a**lenn(copy)
        i=i//10
    if cem==copy:
        print(copy,"armstrong")'''
#tap8
'''def lenn(listt):
    c=0
    for i in listt:
        c+=1
    return c
x=int(input())
i=2
a=[]
while x>1:
    if x%i==0:
        a+=[i]
        x//=i
    else:
        i+=1
for i in range(lenn(a)):
    print(a[i])'''
#tap9
'''x=int(input())
say=-1
cem=0
while x>0:
    a=x%10
    say+=1
    cem+=a*2**say
    x//=10
print(cem)'''
#tap10
'''x=int(input())
yekun=0
say=1
while x>0:
    a=x%2
    x=x//2
    yekun+=say*a
    say=say*10
print(yekun)'''
#tap11
'''a=0
b=1
print(0,1,end=" ")
while a+b<=50:
    c=a+b
    a,b=b,c
    print(c,end=" ")'''
#tap12
#a
'''n=0
cem=0
N=int(input())
while n<=N:
    cem+=n/(1+n**3)**0.5
    n+=1
print(cem)'''
#b
'''suret=0
baslangic=1
mexrec=0
n=int(input())
while baslangic<=n:
    suret+=baslangic**baslangic
    mexrec+=baslangic
    baslangic+=1
print(suret/mexrec)'''
#c
'''n=1
N=int(input())
kesr=0
while n<=N:
    kesr+=(1.1**n+n**2)/5*n
    n+=1
print(kesr)'''
#tap13
'''while True:
    x=int(input("reqemi daxil edin"))
    copy=x
    a=int(input("secim edin"))
    hasil=1
    cem=0
    if a==1:
        while x>0:
            b=x%10
            cem+=b
            x//=10
            output=cem
        print(f"output:{output}")
    if a==2:
        while copy>0:
            b=copy%10
            hasil*=b
            copy//=10
            output=hasil
        print(f"output:{output}")
    if a==3:
        break
    if a<1 or a>3:
        print("sehv")'''
#tap14
'''n=int(input())
x=1
yekun=0
copy=x
copy2=x
while x<=n:
    copy=x
    copy2=x
    uzunluq=0
    while copy>0:
        a=copy%10
        uzunluq+=1
        copy//=10
    yekun=(copy2**2)%(10**uzunluq)
    if yekun==copy2:
        print(f"{copy2}*{copy2}={copy2**2} avtomorf")
    x+=1'''
#tap15
'''i=1
n=int(input())
while i<=n:
    copy=i
    copy2=i
    flaq=1
    while copy>0:
        a=copy%10
        copy=copy//10
        if  a==0 or copy2%a!=0:
            flaq=0
    if flaq==1:
        print(copy2, end=" ")
    i+=1'''
#week3
#tap7
'''maxx=float("-inf")
minn=float("inf")
while True:
    x=input()
    if x=="exit":
        break
    x=int(x)
    if x>maxx:
        maxx=x
    if x<minn:
        minn=x
print(maxx,minn)'''
#tap8
'''def lenn(listt):
    c=0
    for i in listt:
        c+=1
    return c
x=1000
while x<=1500:
    copy=x
    cem_cut=0
    cem_tek=0
    b=[]
    while copy>0:
        a=copy%10
        b+=[a]
        copy=copy//10
    c=b[::-1]
    for i in range(lenn(c)):
        if i%2==0:
            cem_cut+=c[i]
        else:
            cem_tek+=c[i]
    if cem_cut==cem_tek:
        print(x)
    x+=1'''               
#pdf
#tap2_c
'''def lenn(listt):
    c=0
    for i in listt:
        c+=1
    return c
x=int(input())
b=[]
flaq=0
while x>0:
    a=x%10
    b+=[a]
    x//=10
for i in range(lenn(b)):
    for k in range(i+1,lenn(b)):
        if b[i]==b[k]:
            flaq=1
            break
if flaq==1:
    print("tekrarlanan reqem var")
else:
    print("yoxdur")'''
        
        

    
        
        
        


    
    


        
    
            
          
    

    
    




        
    


    

    
        
    
       
    
        
    
    
    
                
                
            
        
        
        



    
    

