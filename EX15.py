nota1 = float(input("Insira a primeira nota: "))
nota2 = float(input("Insira a segunda nota: "))
nota3 = float(input("Insira a terceira nota: "))

peso_n1 = 2
peso_n2 = 3
peso_n3 = 5

media_ponderada = (nota1*peso_n1 + nota2*peso_n2 + nota3*peso_n3) / (peso_n1 + peso_n2 + peso_n3)

print(f"A média ponderada das notas digitadas é {media_ponderada:.2f}")