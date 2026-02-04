import os 
os.system("cls")
#Entrada de dados 
print("Exemplo 01 - Combustivel")
km = float(input("Digite os KM percorridos: "))
litros = float(input("Digite os litros gastos:"))

#Processamento(calculos)
consumo = km / litros

#Saida de dados
print("consumo:" , consumo,"km/l")


