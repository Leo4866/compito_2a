# ES. LISTE


lista = [1, 2, 3, 4, 5 ,6]

def filtra_dispari(lista):
    for numero in lista:
        if numero % 2 == 0:
            print(numero)
        else:
            pass



def somma_indici_dispari(lista):
    for numero in lista:
        if numero % 2 == 0:
            numero += numero
            print(numero)
        else:
            pass

def spezza_lista(lista, indice):


# ES. STRINGHE

    stringa = "ciao ciao come stai"
    def conta_spazi(stringa):
            contatore = 0
            for carattere in stringa:
                if carattere == ' ':
                    contatore += 1
                    print(contatore)
                else:
                    pass

stringa2 = "ciao ciao come stai"

def rimuovi_doppie(stringa2):
    no_doppia=''
    for char in stringa2:
        if char not in no_doppia:
            no_doppia += char
    return no_doppia


def parola_piu_lunga(stringa):
    p-max = None
    max = 0
    L = stringa.split(" ")
    for p in L:
        if len(p) > max:
            p-max = p
            max = len(p)

# ES. DIZIONARI

d = {

    "one" : 1,
    "two" : 2,
    "three" : 3,
}

def prodotto_valori(d):
    p = 1
    val = dict.values(d)
    for num in val:
        p = p * num
        print(p)

