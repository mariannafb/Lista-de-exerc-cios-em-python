x1 = int(input("Insira o valor de X1 no plano cartesinao: "))
y1 = int(input("Insira o valor de Y1 no plano cartesinao: "))
x2 = int(input("Insira o valor de X2 no plano cartesinao: "))
y2 = int(input("Insira o valor de Y2 no plano cartesinao: "))

d = math.sqrt((x2 - x1)**2 + (y2 - y1)**2)

print(f"A distância entre os pontos é {d} unidades.")