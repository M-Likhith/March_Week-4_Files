#variable lenght arguments
'''def check (*a):
    print(a)
    print(type(a))
check()

check(2,3,4,5,6,7,8)

d=[3,4,5,6,7,8,9]
check(*d)

e={10,20,30,40,50}
check(*e)

f={"name":"likhith","course":"python"}           #for dictonary it only print keys
check(*f)'''


'''def check1(*a):
    d=1 #creating a variable
    print(a)
    print(type(a))
    for i in a:
        if type(i) in (int,float):
            d+=i
            print(d)
check1()
check1(2,3,4,5,6,7)
check1(2,3,4,5.2,4.3)
check1(1,3,4,5,4.2,"likhith")'''

#** args(kwargs)
'''def select(**a):
    print(a)
    print(type(a))
select()
details={"id nos":[10,20,30],
         "names":["likhith","mani"],
         "status":["P","A","P"]}
select(**details)'''

'''def sel (**a):
    print(a)
    print(type(a))
    for i in a:
        print(i)
    for i in a.keys():
        print(i)
    for i in a.values():
        print(i)
    for i in a:
        print(a[i])
    for i in a:
        print(i,a[i])
    for i in a.items():
        print(i)
sel()
details={"id nos":[10,20,30],
         "names":["likhith","mani"],
         "status":["P","A","P"]}
sel(**details)'''


#both * and ** usage
'''def final(*a,**b):
    d=2
    print(a)
    print(b)
    print(type(a))
    print(type(b))
    for i in a:
        d=d+i
        print(d)
    for i,j in b.items():
        print("key is:",i)
        print("value is:",j)
final()
data=(2,3,4,5,2.3,4.2)
details={"id nos":[10,20,30],
         "names":["likhith","mani"],
         "status":["P","A","P"]}
final(**details)
final(*data,**details)'''


#chr()
'''print(chr(76))
print(chr(65))'''

#ord()
'''print(ord("a"))
print(ord("z"))'''

#task: print "A" To "Z"
'''for i in range(65,91):
    print(chr(i),end=" ")'''

'''for i in range(97,123):
    print(chr(i),end=" ")'''

#ascii value for the name
a=input("enter your name:")
for i in a:
    print(i,"-",ord(i))
    

