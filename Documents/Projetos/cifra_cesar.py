import random

palavra = input("Digite uma palavra: ")
#Input da mensagem a ser criptografada e descriptografada
qntd_desloc = random.randint(1,25)
#Define o deslocamento da cifra de cesar aleatoriamente

def encripta(string):
    '''Funcao que criptografa uma mensagem utilizando a cifra de cesar '''
    palavra_lista = list(string)
    #Transforma a mensagem em uma lista
    char_aux_ord = ''
    #cria variavel auxiliar para transformar um caracter em um numero inteiro de acordo com a tabela ascii
    lista_encripitada = []
    #inicializa uma lista vazia, para posterior adição dos caracteres transformados em numero inteiro
    for i in range(len(palavra_lista)):
        #itera com um numero inteiro sobre a lista, para poder utilizar o indice da lista para retornar um caracter especifico da posicao
        char_aux_ord = ord(palavra_lista[i]) + qntd_desloc
        #transforma o caracter especifico em numero inteiro e adiciona deslocamento
        if char_aux_ord > 126:
            char_aux_ord = char_aux_ord - 94
            #verifica se o numero nao ultrapassa os limites dos caracteres imprimiveis, e se sim, volta do comeco, ou seja 32
        lista_encripitada.append(chr(char_aux_ord))
        #adiciona a lista encriptada o caracter apos a criptografia
    palavra_encriptada = ''.join(lista_encripitada)
    #transforma a lista encriptada em string
    return palavra_encriptada
    #retorna a string

def descripta(string):
    '''Funcao que descriptografa a string criptografada de acordo com o deslocamento inicialmente determinado'''
    palavra_lista = list(string)
    #transforma a mensagem(string) em uma lista
    char_aux = ''
    lista_descriptada = []
    for i in range(len(palavra_lista)):
        char_aux = ord(palavra_lista[i]) - qntd_desloc
        if char_aux < 32:
            char_aux = char_aux + 94
        lista_descriptada.append(chr(char_aux))
    palavra_descriptada = ''.join(lista_descriptada)
    return palavra_descriptada



palavra = encripta(palavra)
print(palavra)
palavra = descripta(palavra)
print(palavra)
#teste da funcionalidade das funçoes
