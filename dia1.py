nome = input("Seu nome: ")
idade = int(input("Sua idade: "))
print(f"Olá, {nome}! Daqui a 5 anos você terá {idade + 5}.")

a = float(input("digite o número aqui: "))
b = float(input("digite o segundo número: "))

print(f"Soma: {a + b}")
print(f"Subtração: {a - b}")
print(f"Multiplicação: {a * b}")

if b != 0:
    print(f"Divisão: {(a / b):.2f}")   
else:
    print ("Divisão: não da pra dividir por zero.")