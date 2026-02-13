print("Calculadora Python")
numero1 = float(input("Digite o primeiro número: "))
numero2 = float(input("Digite o segundo número: "))
operacao = input("Digite a operação (+, -, *, /): ")
if operacao == "+":
    resultado = (numero1 + numero2)
    print("O resultado da sua soma é", resultado)
elif operacao == "-":
    resultado = (numero1 - numero2)
    print("O resultado da sua subtração é", resultado)
elif operacao == "*":
    resultado = (numero1 * numero2)
    print("O resultado da sua multiplicação é", resultado)
elif operacao == "/":
    if numero2 != 0:
        resultado = (numero1 / numero2)
        print("O resultado da sua divisão é", resultado)
    else:
        resultado = "Erro: Divisão por zero"
else:
    resultado = "Insira uma operação que foi fornecida: (+,-,*,/)"