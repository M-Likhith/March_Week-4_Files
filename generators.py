#generators
'''a=[i for i in range(16)]
print(a)
print(type(a))'''

'''a=(i for i in range(16))
print(*a)
print(type(a))'''

'''a=(i for i in range(16))
print(list(a))
print(tuple(a))
print(set(a))
print(type(a))'''


#yield
'''a,b=[int(x) for x in input("enter the values:").split(",")]
def check(a,b):
    while a<b:
        yield a
        a=a+1
        yield a
print(*check(a,b))'''

'''a,b=[int(x) for x in input("enter the values:").split(",")]
def check(a,b):
    while a<b:
        a=a+1
        return a
print(check(a,b))'''

#yield vs return
'''def mygen():
    #return "python"
    #return "java"
    #return "c"
    return "python","java","c"
print(mygen())'''

def mygen():
    yield "apple"
    yield "orange"
    yield "grapes"
print(*mygen())

#next()
d=mygen()
print(next(d))
print(next(d))
print(next(d))
print(next(d))

