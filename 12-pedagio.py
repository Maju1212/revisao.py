import os 
os.system("cls")

tipo = int(input("1-carro  2-moto  3-caminhão:"))

if tipo == 1:
    print("Valor: R$10")
elif tipo == 2:
    print("Valor: R$5")
elif tipo == 3:
    print("Valor: R$20")
else:
    print("Tipo inválido")