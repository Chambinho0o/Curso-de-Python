#Faça um programa que receba um número, e identifique se ele é positivo ou negativo e par ou impar
numero = float(input("Digite um número: "))
if numero>0:
    print("O numero é positivo! \n")
if numero==0:
    print("O numero é zero! \n")
if numero<0:
    print("O número é negativo! \n ")
if numero%2 == 0:
    print("O número é par! \n")
else:
    print("O número é impar! \n")
print(20*"x_x_")