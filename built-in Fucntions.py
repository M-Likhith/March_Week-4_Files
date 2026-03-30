#fromkeys: this keyword will be used for only dictionary
'''a="codegnan"
print(a)
print(list(a))
print(tuple(a))
print(set(a))
#print(dict(a))'''

'''b=dict.fromkeys(a)
print(b)'''

'''b=dict.fromkeys(a,"likhith")
print(b)'''

'''b["o"]="python"
print(b)'''


#eval()
'''while True:
    a=int(input("a value:"))
    b=int(input("b value:"))
    print(a+b)'''

'''while True:
    a=float(input("a value:"))
    b=float(input("b value:"))
    print(a+b)'''

'''while True:
    a=input("a value:")
    b=input("b value:")
    print(a+b)'''

'''while True:
    a=complex(input("a value:"))
    b=complex(input("b value:"))
    print(a+b)'''

'''while True:
    a=eval(input("a value:"))
    b=eval(input("b value:"))
    print(a+b)'''


#zip(): we can combine multiple collections into one collection
'''a=[10,20,30,40,50]
names=["motu","patlu","nobitha","shinchan","doremon"]
print(a+names)

b=zip(a,names)
print(b)

b=list(zip(a,names))
print(b)

c=tuple(zip(a,names))
print(c)

d=set(zip(a,names))
print(b)

e=dict(zip(a,names))
print(e)'''


#enumerate(): we can give counter to the collection
names=["motu","patlu","nobitha","shinchan","doremon"]
for i in range(len(names)):
    print(i,names[i])

b=list(enumerate(names))
print(b)

c=list(enumerate(names,100))
print(c)

d=set(enumerate(names))
print(d)
