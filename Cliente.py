#CLIENTE
import asyncio
import websockets 
import random
import time

space = ""


async def enviar_mensagem():
   
    uri = "ws://192.168.56.1:8765" # Lembre de substituir pelo IP da máquina (servidor), mantenha a porta!
   
    async with websockets.connect(uri) as websocket:
           print(space)
           print("                   ========== SALVE A CAPIVARINHA   ==========                         ")
           print("========== Você possui 3 Chances para acertar o valor e salvar a Capivarinha ==========")
           print(space)
           
           print("=============================================================")
           print(" 🦫......................................................🚗 ")
           print("=============================================================")
           print(space)
     
           numero_secreto = random.randint(1, 101)
           tentativas = 3
           while True:
                 valor = int(input("Digite um número entre 1 e 100:"))
                 if(valor == numero_secreto):
                      
                      print(space)
                      print("Parabéns, Você salvou a Capivarinha 😊👏")
                      print(space)
                     
                      print("=============================================================")
                      print(" 🦫..........................................................")
                      print("=============================================================")
                      print(space)
                      print(space)
                      time.sleep(5)
                      break
                 
                 elif(valor > numero_secreto ):
                    tentativas = tentativas - 1

                    if (tentativas == 0):
                            print(space)
                            print("Acabou suas chances,a Capivarinha morreu 😭☠️")
                            print(space)

                            print("=============================================================")
                            print(" 🪦..........................................................")
                            print("=============================================================")
                            print("O número era", numero_secreto)
                            time.sleep(5)
                            break
                         

                 

                    if(tentativas == 2):
                            print(space)
                            print("Você errou 😥")
                            print("Você possui", tentativas ," Tentativa(s) de 3 para salvar a Capivarinha 🫥")
                            print(space)
                            print("=============================================================")
                            print("🦫.......................................🚗................")
                            print("=============================================================")
                            print("DICA: Muito alto o número! , busque um número menor.")
                            print(space)
                            print(space)

                    if(tentativas == 1):
                        print(space)
                        print("Você errou 😥")
                        print("Você possui", tentativas ," Tentativa(s) de 3 para salvar a Capivarinha 🫥")
                        print(space)
                        print("=============================================================")
                        print("🦫...............🚗.......................................")
                        print("=============================================================")
                        print("DICA: Muito alto o número! , busque um número menor.")
                        print(space)
                        print(space)

                 else:
                        tentativas = tentativas - 1
                        if (tentativas == 0):
                            print(space)
                            print("Acabou suas chances,a Capivarinha morreu 😭☠️")
                            print(space)
                     
                            print("=============================================================")
                            print(" 🪦..........................................................")
                            print("=============================================================")
                            print("O número era", numero_secreto)
                            time.sleep(5)
                            break

                        if(tentativas == 2):
                            print(space)
                            print("Você errou 😥")
                            print("Você possui", tentativas ," Tentativa(s) de 3 para salvar a Capivarinha 🫥")
                            print(space)
                            print("=============================================================")
                            print("🦫.......................................🚗................")
                            print("=============================================================")
                            print("DICA: Muito baixo o número! , busque um número maior.")
                            print(space)

                        if(tentativas == 1):
                            print(space)
                            print("Você errou 😥")
                            print("Você possui", tentativas ," Tentativa(s) de 3 para salvar a Capivarinha 🫥")
                            print(space)
                            print("=============================================================")
                            print("🦫...............🚗.......................................")
                            print("=============================================================")
                            print("DICA: Muito baixo o número! , busque um número maior.")
                            print(space)
                            print(space)
       

             


               


# Executa o cliente
asyncio.run(enviar_mensagem())


#asyncio.get_event_loop().run_until_complete(enviar_mensagem())

