# nota = float(input('qual foi sua nota ? ')) 
# if nota >= 8 :
#     print('Voce foi aprovado! ')
# elif nota >= 5 :
#     print('voce esta de recuperação ')
# else :
#     print('Voce foi reprovado!')


numero = float(input('digite o numero !'))
match numero :
    case a if a > 0:
            print ('numero positivo') 
    case a if a < 0:
            print ('numero negativo') 
    case a if a == 0 :
            print ('numero neutro') 
    case _ :
            print ('invalido ') 
