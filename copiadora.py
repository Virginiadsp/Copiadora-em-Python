#Mensagem com meu nome 
print('Olá! Bem-vindo a copiadora de Virgínia!') 
 
#Escolhendo o serviço 
def escolhaservico(): 
    while True: 
        print('Escolha o Serviço desejado:') 
        print('DIG: Digitalização') 
        print('ICO: Impressão colorida') 
        print('IBP: Impressão preto e branco') 
        print('FOT: Fotocópia') 
 
        opcao = str(input('>>:')).strip().upper() 
 
        if opcao == 'DIG': 
            servico = 1.10 
        elif opcao == 'ICO': 
            servico = 1.00 
        elif opcao == 'IBP': 
            servico = 0.40 
        elif opcao == 'FOT': 
            servico = 0.20 
        else: 
            print('Opção inválida. Por favor, tente novamente.') 
            continue 
        break 
    return servico 

#Número de páginas + desconto 
def numpag(): 
    while True: 
        try: 
            nume = int(input('Digite o número de páginas desejado: ')) 
 
            if nume >= 20000: 
                print('Não aceitamos tantas páginas por vez.') 
                continue 
            elif nume >= 2000: 
                print('Desconto de 25%') 
                nume_com_desconto = nume * 0.75 
            elif nume >= 200: 
                print('Desconto de 20%') 
                nume_com_desconto = nume * 0.80 
            elif nume >= 20: 
                print('Desconto de 15%') 
                nume_com_desconto = nume * 0.85 
            elif nume > 0: 
                print('Sem desconto') 
                nume_com_desconto = nume 
            else: 
                print('Digite um número positivo.') 
                continue   
            break   
        except: 
            print('Por favor, entre com o número de páginas novamente.') 
            continue   
    return nume_com_desconto 

#Serviço adicional 
def servico_extra(): 
    while True: 
        try: 
            print('1 - Encadernação simples = R$15,00') 
            print('2 - Encadernação capa dura = R$40,00') 
            print('0 - Não desejo mais nada') 
            extra = int(input('Deseja adicionar um serviço adicional? ')) 
 
            if extra == 1: 
                valor_extra = 15 
            elif extra == 2: 
                valor_extra = 40 
            elif extra == 0: 
                valor_extra = 0 
            else: 
                print('Opção inválida. Digite 0, 1 ou 2.') 
                continue 
            break 
        except: 
            print('Opção inválida. Digite novamente.') 
            continue 
    return valor_extra 

#Resumo do pedido 
try: 
    servico = escolhaservico() 
    nume = numpag() 
    extra = servico_extra() 
 
    total = (servico * nume) + extra 
 
    print(f'Valor por página: R${servico:.2f}') 
    print(f'Páginas (ajustadas com desconto): {nume:.2f}') 
    print(f'Serviço adicional: R${extra:.2f}') 
    print(f'Total a pagar: R${total:.2f}') 
except Exception as e: 
    print(f'Ocorreu um erro inesperado: {e}') 