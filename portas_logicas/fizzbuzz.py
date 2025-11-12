# autor: Leandro
# projeto: FizzBuzz
# versão: v1
# descrição: o fizzbuzz é um exercicio que imprime números de 1 à 100, sempre que o numero é multiplo de 3 ele imprime "Fizz", 
# sempre que é multiplo de 5 ele imprime "Buzz" se é multiplo de 3 e 5 imprime "FizzBuzz"

numero = 1

# caso usando o While
while numero <= 100:
    if numero % 3 == 0:
        if numero % 5 == 0:
            print("FizzBuzz")
        else:
            print("Fizz")
    elif numero % 5 == 0:
        print("Buzz")
    else:
        print(numero)
    numero = numero + 1
print("")
print("")
print("------FIM-------")    

# caso usando o For

#PARA cada elemento entre 1 e 100
for i in range(1,101):
    if i % 3 == 0 and i % 5 == 0:
        print("FizzBuzz")
    elif i % 3 == 0:
        print("Fizz")
    elif i % 5 == 0:
        print("Buzz")
    else:
        print(i)

print("")
print("")
print("------FIM-------") 


# -------------- informe de um numero ------------

fizzbuzz = int(input("Informe um número: "))

if fizzbuzz % 3 == 0 and fizzbuzz % 5 == 0:
    print("FizzBuzz")
elif fizzbuzz % 3 == 0:
    print("Fizz")
elif fizzbuzz % 5 == 0:
    print("Buzz")
else:
    print(fizzbuzz)


