
print("1 - Par ou Ímpar")
print("2 - Compare o número")
print("3 - Dobro")
op = int(input("Escolha uma opção: ")) #Quando se coloca int, não se coloca aspas no número do case
match op:
    case 1: #Quando se coloca int, não se coloca aspas no número do case
        print("1 é Par ou ímpar")
        num = int(input("Número: "))
        if num %2==0:
            print(f"{num} é par")
        else:
            print(f"{num}é ímpar")
    case 2:
        print("2 - Compare o número")
        x = int(input("1º Valor: "))
        y = int(input("2º Valor: "))
        if x>y:
            print(f"{x} é maior que {y}")
        elif x<y:
            print(f"{x} é maior que {y}")
        else:
            print(f"{x} é igual ao {y}")
    case 3:
        print("3 - dobro")
        num = int(input("Número: "))
        print(f"O dobro de {num} é {num * 2}")
    case _:
        print("Opção Invalida!")


    


