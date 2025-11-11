print("__________________________________________________")
print("----------------------MENU------------------------")
print("__________________________________________________")
print(" Opção 1 - Viagem a Paris ")
print(" Opção 2 - Viagem a Paris/Alojamento ")
print(" Opção 3 - Viagem a Paris/Alojamento/Alimentação ")
print(" Opção 4 - Viagem a Paris/Alojamento/Museus  ")

opcao  = int(input("Escolha uma  das opções meu caro cliente :"))

alimentaçao = 240
alojamneto = 340
viagem = 600
museus = 275
preco_total =0

match opcao :
    case 1:
        preco_total = viagem
      
    case 2:
        preco_total = viagem + alojamneto
    case 3:
        preco_total = viagem + alojamneto + alimentaçao
    case 4:
        preco_total = viagem + alojamneto + museus   


print("Você gastou {}€" .format(preco_total))