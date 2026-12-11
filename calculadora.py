
#!/usr/bin/env python3

def adicionar(a, b):
    return a + b

def subtrair(a, b):
    return a - b

def multiplicar(a, b):
    return a * b

def dividir(a, b):
    return a / b

while True:
    print("\n1 - Adicionar")
    print("2 - Subtrair")
    print("3 - Multiplicar")
    print("4 - Dividir")
    print("0 - Sair")
    
    operacao = input("Escolha uma operação: ")
    
    if operacao == "0":
        print("Encerrando a calculadora...")
        break
        
    if operacao not in ["1", "2", "3", "4"]:
        print("Opção inválida. Tente novamente.")
        continue

    num1 = float(input("Digite o primeiro número: "))
    num2 = float(input("Digite o segundo número: "))

    if operacao == "1":

        print("Resultado:", adicionar(num1, num2))
    elif operacao == "2":
        print("Resultado:", subtrair(num1, num2))
    elif operacao == "3":
        print("Resultado:", multiplicar(num1, num2))
    elif operacao == "4":
        if num2 != 0:
            print("Resultado:", dividir(num1, num2))
        else:
            print("Erro: não é possível dividir por zero")


