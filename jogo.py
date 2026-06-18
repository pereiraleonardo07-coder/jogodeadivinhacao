print("********************************")
print("Bem vindo ao jogo de Adivinhação")
print("********************************")

numerosecreto = 40

chute = inpunt("Digite o seu número: ")
print ("Vc digitou o seu número:")

chuteNumerico =int(chute)

acertou = chuteNumerico == numerosecretos
maior = chuteNumerico > numerosecreto
       print ("Você acertou!") 
else:
       print("Você errou!")
 #voce digitar qualquer numero vou verificar se acertou ou errou
if(numerosecreto == chuteNumerico):