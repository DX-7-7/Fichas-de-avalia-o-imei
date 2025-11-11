
n1 = float(input("digite o primeiro numero que deseija :"))
n2 = float(input("digite o segundo numero que deseija :"))
print("___________________________________________________")
print("          1- SOMA ")
print("           2- SUBTRACAO ")
print("           3- MULTIPLICACAO ")
print("           4- Divisao ")
print("_____________________________________________")
opcoes = int(input("Escolha uma das 4 opcoes : "))
match opcoes:
    case 1:
        resultado = n1 + n2
        print(n1, "+", n2, "=", resultado)
    case 2:
        resultado = n1 - n2
        print(n1, "-", n2, "=", resultado)
    case 3:
        resultado = n1 * n2
        print(n1, "*", n2, "=", resultado)
    case 4:
        if n2 == 0:
            print("Erro: divisão por zero")
        else:
            resultado = n1 / n2
            print(n1, "/", n2, "=", resultado)
    case _:
        print("Operação inválida")