#tap1
'''x=int(input())
y=int(input())
if x>y:
    print(f"{x} boyukdur")
else:
    print(f"{y} boyukdur")'''
#tap2
'''x=int(input())
if x>0:
    print('musbet')
else:
    print('menfi')'''
#tap3
'''x=int(input())
y=int(input())
z=int(input())
ededi_orta=(x+y+z)/3
if ededi_orta>=85:
    print('excellent')
elif ededi_orta>=75 and ededi_orta<85:
    print('very good')
elif ededi_orta>=65 and ededi_orta<75:
    print('good')
elif ededi_orta>=50 and ededi_orta<65:
    print('pass')
else:
    print('fail')
print(x,y,z,ededi_orta)'''
#tap4
'''x=int(input())
if x%3==0:
    print("3-e bolunur")
else:
    print("3-e bolunmur")'''
#tap5
'''x=int(input())
if x%6==0:
    print("6-ya bolunur")
else:
    print("6-ya bolunmur")'''
#tap6
'''x=int(input())
if x%2==0:
    print("cut")
else:
    print("tek")'''
#tap7
'''x=int(input())
y=int(input())
z=int(input())
cem=x+y+z
if x==y and y==z and x==z:
    cem=(x+y+z)*3
print(cem)'''
#tap8
'''x=int(input())
y=int(input())
z=int(input())
cem=x+y+z
if x==y or y==z or x==z:
    cem=0
print(cem)'''
#tap9
#a*x**2+b*x+c
'''a=int(input())
b=int(input())
c=int(input())
diskriminat=b**2-(4*a*c)
import math
if diskriminat>0:
    print("tenliyin 2 koku var")
    kok1=(-b+ math.sqrt(diskriminat))/(2*a)
    kok2=(-b- math.sqrt(diskriminat))/(2*a)
    print(kok1,kok2)
elif diskriminat<0:
    print("tenliyin heqiqi koku yoxdur")
else:
    print("tenliyin 2 beraber koku var")
    kok=(-b+ math.sqrt(diskriminat))/(2*a)
    print(kok)'''
#tap10
'''x=int(input())
if x>1000:
    endirim=x*0.1
    qiymet=x-endirim
else:
    qiymet=x
print(qiymet)'''
#tap11
'''x=int(input())
if x>1000:
    endirim=x*0.05
    qiymet=x-endirim
elif x<1000 and x>500:
    endirim=x*0.03
    qiymet=x-endirim
else:
    qiymet=x
print(qiymet)'''
#tap12
'''x=int(input())
y=int(input())
if x>y:
    print(f"{x} boyukdur")
elif x<y:
    print(f"{x} kicikdir")
else:
    print("beraberdir")'''
#tap13
'''from random import*
x=randint(0,100)
y=randint(0,100)
z=randint(0,100)
if (x>y and y>z) or (z>y and y>x) :
    print(f"{y} mediandir")
elif (y>x and x>z) or (z>x and x>y):
    print(f"{x} mediandir")
else:
    print(f"{z} mediandir")
print(x,y,z)'''
#tap14
'''x=int(input())
if x==3:
    print("triangle")
elif x==4:
    print("Quadrilateral")
elif x==5:
    print("pentagon")
elif x==6:
    print("hexagon")
elif x==7:
    print("heptagon")
elif x==8:
    print("octagon")
elif x==9:
    print("nonagon")
elif x==10:
    print("decagon")
else:
    print("xeta")'''
#tap15
'''il=int(input())
ay=str(input())
if ay=="yanvar" or ay=="mart" or ay=="may" or ay=="iyul" or ay=="avqust" or ay=="oktyabr" or ay=="dekabr":
    print("31 gun")
elif ay=="aprel" or ay=="iyun" or ay=="sentyabr" or ay=="noyabr":
    print("30 gun")
elif ay=="fevral":
    if il%2==0:
        print("29 gun")
    else:
        print("28 gun")'''
#tap16
'''asif=int(input())
vasif=int(input())
agasif=int(input())
if asif>vasif and asif>agasif:
    print("asif hamidan boyukdur")
elif vasif>asif and vasif>agasif:
    print("vasif hamidan boyukdur")
elif agasif>asif and agasif>vasif:
    print("agasif hamidan boyukdur")
elif asif==vasif and asif>agasif:
    print("asif ve vasif agasifden boyukdur")
elif asif==agasif and asif>vasif:
    print("asif ve agasif vasifden boyukdur")
elif vasif==agasif and vasif>asif:
    print("vasif ve agasif asifden boyukdur")'''
#tap17
'''x=int(input())
y=int(input())
z=int(input())
if (x==y and x!=z) or (x==z and x!=y) or (y==z and y!=x):      
    print("beraberyanli")
elif x==y and x==z and y==z:
      print("beraberterefli")
else:
      print("muxtelifterefli")'''
#tap18
'''x=float(input())
if x<130 and x>106:
    print("jackhammer ve gas lawnmower araligi")
elif x<106 and x>70:
    print("alarm clock ve gas lawnmower araligi")
elif x<70 and x>40:
    print("alarm clock and quiet room araligi")
elif x==130:
    print("jackhammer")
elif x==106:
    print("gas lawnmower")
elif x==70:
    print("alarm clock")
elif x==40:
    print("quiet room")
elif x>130:
    print("maksimal qiymetden boyuk")
elif x<40:
    print("minimal qiymetden kicik")'''
#tap19
'''x=int(input())
if x%400==0:
    print("uzun il")
elif x%400!=0 and x%100==0:
    print("uzun il deyil")
elif x%100!=0 and x%4==0:
    print("uzun il")
else:
    print("uzun il deyil")'''      
#tap20
'''x=float(input())
if x<2:
    print("micro")
elif x>=2 and x<3:
    print("very minor")
elif x>=3 and x<4:
    print("minor")
elif x>=4 and x<5:
    print("light")
elif x>=5 and x<6:
    print("moderate")
elif x>=6 and x<7:
    print("strong")
elif x>=7 and x<8:
    print("major")
elif x>=8 and x<10:
    print("great")
elif x>=10:
    print("meteoric")'''
#tap21
'''setir=int(input())
sutun=str(input())
if sutun=="a":
    sutun_reqem=1
elif sutun=="b":
    sutun_reqem=2
elif sutun=="c":
    sutun_reqem=3
elif sutun=="d":
    sutun_reqem=4
elif sutun=="e":
    sutun_reqem=5
elif sutun=="f":
    sutun_reqem=6
elif sutun=="g":
    sutun_reqem=7
elif sutun=="h":
    sutun_reqem=8
if (sutun_reqem+setir)%2==0:
    print("qara")
elif (sutun_reqem+setir)%2!=0:
    print("ag")
elif setir>8:
    print("xeta")
elif sutun!=a or sutun!=b or sutun!=c or sutun!=d or sutun!=e or sutun!=f or sutun!=g or sutun!=h:
    print("xeta")'''
#tap22
#a
'''x=float(input())
y=float(input())
if (y>=x**2-2 and y<=x) or (y>=x**2-2 and y<=-x):
    print("daxildir")
else:
    print("daxil deyil")'''
#b
'''x=float(input())
y=float(input())
if (x**2+y**2<=1 and y>=x) or (x**2+y**2<=1 and y<=x and x<=0):
    print("daxildir")
else:
    print("daxil deyil")'''
#c
'''x=float(input())
y=float(input())
if (x**2+y**2<=1 and y<=x)or (x**2+y**2<=1 and y>=-x):
    print('daxildir')
else:
    print("daxil deyil")'''
#d
'''x=float(input())
y=float(input())
if (y>=2*x**2 and y>=1-x and x<=1) or (y<=2*x**2 and x<=1 and y>=1-x and x>=0 and y>=0):
    print("daxildir")
else:
    print("daxil deyil")'''
#e
'''x=float(input())
y=float(input())
if (x**2+y**2<=1 and x>=0) or (y<=1 and y>=x-1 and x>=0):
    print("daxildir")
else:
    print("daxil deyil")'''
#f
'''x=float(input())
y=float(input())
if x**2+y**2<=1 or (y<=1 and x<=1 and x>=0 and y>=0):
    print("daxildir")
else:
    print("daxil deyil")'''
#g
'''x=float(input())
y=float(input())
if (y<=-x+4 and y>=1/x and x>=0 and y>=0) or (y>=-x-4 and y<=1/x and x<=0 and y<=0):
    print("daxildir")
else:
    print("daxil deyil")'''
#h
'''x=float(input())
y=float(input())
if (y>=x**2 and y<=1) or (y<=-x**2 and y>=-1):
    print('daxildir')
else:
    print('daxil deyil')'''
#j
'''x=float(input())
y=float(input())
if x**2+y**2>=4 and y<=x and y>=-2 and x<=0 and y<=0:
    print("daxildir")
else:
    print("daxil deyil")'''
#k
#parabolanin tepe noqtesi dusturu ile x<=2 ni tapdim
'''x=float(input())
y=float(input())
if (y>=(x-2)**2-3 and abs(y)<=x and x>=0 and y>=0) or (y>=(x-2)**2-3 and abs(y)>=x and x>=0 and y<=0)\
   or (y<=(x-2)**2-3 and x>=0 and abs(y)<=x and x<=2):
    print("daxildir")
else:
    print("daxil deyil")'''
#l
'''x=float(input())
y=float(input())
if (x**2+y**2<=25 and x<=0 and y<=0) or (x**2+y**2<=25 and x<=0 and y>=0 and y>=x+2):
    print("daxildir")
else:
    print("daxil deyil")'''
#m
"""x=float(input())
y=float(input())
if (x**2+y**2<=1 and y>=0 and x<=0) or (x**2+y**2<=1 and x>=0 and y<=0)\
   or (x**2+y**2<=1 and x>=0 and y>=0 and y<=1-x):
    print("daxildir")
else:
    print("daxil deyil")"""
#n
"""x=float(input())
y=float(input())
if (x**2+y**2<=1 and y>=x) or (x**2+y**2>=1 and y<=1 and x>=-1 and y>=0 and x<=0):
    print("daxildir")
else:
    print("daxil deyil")"""

