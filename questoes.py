'''nome = input("Digite o seu nome: ")
idade = input("Digite a sua idade: ")

print(f"Olá, {nome}! Você tem {idade} anos. Seja bem-vindo(a)!")

num1 = float(input("Digite o primeiro número: "))
num2 = float(input("Digite o segundo número: "))
num3 = float(input("Digite o terceiro número: "))
media = (num1 + num2 + num3) / 3

print(f"A média aritmética é: {media:.3f}")

dias = int(input("Digite a quantidade de dias: "))
horas = int(input("Digite a quantidade de horas: "))
minutos = int(input("Digite a quantidade de minutos: "))

segundos = dias * 24 * 3600 + horas * 3600 + minutos * 60

print(f"Total em segundos: {segundos}")


celsius = float(input("Digite a temperatura em graus Celsius: "))
fahrenheit = (celsius * 9/5) + 32

print(f"{celsius}°C equivalem a {fahrenheit:.2f}°F")


num = int(input("Digite um número inteiro: "))

if num % 2 == 0:
    print(f"O número {num} é par.")
else:
    print(f"O número {num} é ímpar.")


a = int(input("Digite o primeiro número: "))
b = int(input("Digite o segundo número: "))
c = int(input("Digite o terceiro número: "))

maior = max(a, b, c)

print(f"O maior número é: {maior}")

a = int(input("Digite o primeiro número: "))
b = int(input("Digite o segundo número: "))
c = int(input("Digite o terceiro número: "))

menor = min(a, b, c)

print(f"O menor número é: {menor}")



a = int(input("Digite o primeiro número: "))
b = int(input("Digite o segundo número: "))
c = int(input("Digite o terceiro número: "))

numeros = [a, b, c]
numeros.sort()

print(f"O valor do meio é: {numeros[1]}")


n1 = float(input("Digite a primeira nota: "))
n2 = float(input("Digite a segunda nota: "))
n3 = float(input("Digite a terceira nota: "))

media = (n1 + n2 + n3) / 3

if media >= 60:
    print(f"Média {media:.2f} → Aluno aprovado!")
else:
    print(f"Média {media:.2f} → Aluno reprovado.")

idade = int(input("Digite a sua idade: "))

if 0 <= idade <= 12:
    print("Você é uma criança.")
elif 13 <= idade <= 20:
    print("Você é um adolescente.")
elif 21 <= idade <= 60:
    print("Você é um adulto.")
elif idade > 60:
    print("Você é um idoso.")
else:
    print("Idade inválida.")


for i in range(1, 101):
    print(i)


i = 1
while i <= 100:
    if i % 2 != 0:
        print(i)
    i += 1


soma = 0
for i in range(5):
    num = float(input(f"Digite o {i+1}º número: "))
    soma += num

media = soma / 5

print(f"Soma: {soma}")
print(f"Média: {media:.2f}")


dias = ("domingo", "segunda-feira", "terça-feira", "quarta-feira",
        "quinta-feira", "sexta-feira", "sábado")

numero = int(input("Digite um número entre 1 e 7: "))

if 1 <= numero <= 7:
    print(f"O dia correspondente é: {dias[numero - 1]}")
else:
    print("Número inválido. Digite de 1 a 7.")'''



produto = {
    "código": 100,
    "nome": "Iphone 13",
    "estoque": 15,
    "preço": 4900
}

print(f"Código: {produto['código']}")
print(f"Nome: {produto['nome']}")
print(f"Estoque: {produto['estoque']}")
print(f"Preço: R${produto['preço']}")
