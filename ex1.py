a,b,c = map(int, input().split())

if(a > 0 and b > 0 and c > 0):
    if(a == b and a == c):
        print('Triangulo equilatero')
    elif(a == b or a == c or b == c):
        print('Triangulo isosceles')
    else:
        print('Triangulo escaleno')
else:
    print(f'Nao e possivel formar um triangulo com os valores{a}, {b}, {c}')