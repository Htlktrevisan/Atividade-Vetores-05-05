numeros = []

for i in range(4) :
    num = int(input("Inserir um número: "))
    numeros.append(num)

print(numeros)
numeros.remove(int(input("Qual Numero vc quer remover:")))


print(sorted(numeros))
print(numeros.index(2))