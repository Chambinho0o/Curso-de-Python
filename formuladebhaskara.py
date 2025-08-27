#--------FORMULA DE BHASKARA--------#
#ax² + bx + c
#delta = b²-4.a.c
#delta <0 : nao tem raiz real
#delta == 0 : 1 raiz
#delta > 0 : 2 raizes
print("Calcular equação do 2º grau \n")
print("Voce vai digitar os valores dos coeficientes da equação: ax² + bx + c\n")
a = int(input("Digite o valor de 'a': "))
b = int(input("Digite o valor de 'b': "))
c = int(input("Digite o valor de 'c': "))
print("Cálculo do delta \n")
delta = b**2 -4*a*c
print(f"Este é o valor do delta: {delta}")    

if delta>0:
    raiz1 = (-b+(delta)**0.5)/2*a
    raiz2 = (-b-(delta)**0.5)/2*a
    print(f"As raizes dao equação {a}x²{b}x+{c} são {raiz1} e {raiz2}")
    #print(f"Raiz 1 é igual a: {raiz1:.2f}")
    #print(f"Raiz 2 é igual a: {raiz2:.2f}")
else:
    print("Não existe raiz real \n")