class Obras:
    def __init__(self, engenheiro, local, prazo) :
        self.engenheiro = engenheiro
        self.local =  local
        self.prazo = prazo

    def Listar_dados_colhidos(self) :
        return f'engenheiro : {self.engenheiro}, local : {self.local}, prazo : {self.prazo}'
    
class Contrutora:
    def __init__(self):
        self.obras = []
    
    def adicionar_obras_lista(self,obra) :
        self.obras.append(obra) 

    def mostrar_lista_obras(self,obra) :
        if obra not in self.obras:
            print('❌Não possui nenhuma obra no cadastro ainda!❌')

        else:
            for obra in self.obras:
                print(f'{obra.Listar_dados_colhidos()}')

    def Salvar_dados_obra(self,nome_arquivo) :
        with open(nome_arquivo, 'w') as arquivo:
            for obra in self.obras:
                arquivo.write(f'{obra.engenheiro}, {obra.local}, {obra.prazo}\n')

    def Limpar_dados(self) :
        self.obras.clear()          


class main():
    construtora= Contrutora()

    while True:
        try:
            print()
            print('=======================================')
            print('🔨🔨Mini Projeto Cadastro De Obras🔨🔨')
            print('=======================================\n')
            print('Esccolha uma opção entre (1 a 5)\n')
            print('1.Adiconando dados da obra ao cadastro da construtora')
            print('2.Mostrar lista de obras')
            print('3.Salvar dados adicionados')
            print('4.Limpar lista')
            print('5.Para sair\n')
            opcao = int(input('Digite uma opção: '))
            
            if opcao == 1:
                engenheiro = input('Digite o nome do engenherio: ')
                local = input ('Digite o local da obra: ')
                prazo = input ('Digite o prazo de entrega: ')
                dados = Obras (engenheiro,local,prazo)
                construtora.adicionar_obras_lista(dados)
                print()
                print('🎈Dados da obra cadastrado com sucessso!🎈')

            elif opcao == 2 :
                print()
                print('🔎mostrando dados ja cadastrados🔎')
                print()
                construtora.mostrar_lista_obras(dados)

            elif opcao == 3:
                print()
                nome_arquivo = input('📝Digite o nome do arquivo quer será salvo📝: ')
                construtora.Salvar_dados_obra(nome_arquivo)

            elif opcao == 4:
                construtora.Limpar_dados()
                print()
                print('🗑Lista limpa com sucesso!🗑')

            elif opcao == 5:
                print('saindo...')
                break

            else :
                print('❌Opção inválida, digite uma opção de (1 a 5)')
        
        except ValueError:
            print('❌Entrada inválida , digite uma opção de (1 a 5)')

if __name__=='__main__':
    main()
