a,b,c = map(int, input().split())

if(b > a):
    aux = b
    b = a
    a = aux
if(c > a):
    aux = c
    c = a
    a = aux
if(c > b):
    aux = c
    c = b
    b = aux
print(c,b,a)