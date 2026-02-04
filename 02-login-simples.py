import os 
os.system("cls")
#Entrada de dados 
print("Exemplo 02 - Login simples")

usuario = input("Digite seu usuário:")
senha = input("Digite sua senha:")

#Verificar os dados
if usuario == "admin":
    senha = input("Digite sua senha:")
    if senha == "1234":
        print("Acesso liberado!")
    else:
        print("Senha incorreta!")
else:
    print("Dados incorretos!")

print("Fim do programa.")

