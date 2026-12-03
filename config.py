import random
import time

def exibir_banner():
    print("=" * 45)
    print("       🎯 JOGO DA ADIVINHAÇÃO 🎯       ")
    print("=" * 45)
    print("Tente descobrir o número secreto!\n")

def escolher_dificuldade():
    print("Escolha o nível de dificuldade:")
    print("1 - Fácil   (1 a 50  | 10 tentativas)")
    print("2 - Médio   (1 a 100 | 7 tentativas)")
    print("3 - Difícil (1 a 200 | 5 tentativas)")
    
    while True:
        escolha = input("\nDigite o número da dificuldade (1, 2 ou 3): ")
        if escolha == "1":
            return 50, 10
        elif escolha == "2":
            return 100, 7
        elif escolha == "3":
            return 200, 5
        else:
            print("Opção inválida! Digite 1, 2 ou 3.")

def jogar():
    exibir_banner()
    limite_maximo, tentativas = escolher_dificuldade()
    numero_secreto = random.randint(1, limite_maximo)
    pontos = 1000
    
    print(f"\nÓtimo! Pensei em um número entre 1 e {limite_maximo}.")
    print(f"Você começa com {pontos} pontos e tem {tentativas} tentativas.\n")

    for rodada in range(1, tentativas + 1):
        print(f"--- Tentativa {rodada} de {tentativas} ---")
        
        # Validação para garantir que o jogador digite apenas números
        while True:
            try:
                chute = int(input(f"Digite seu palpite (1 a {limite_maximo}): "))
                if 1 <= chute <= limite_maximo:
                    break
                else:
                    print(f"Por favor, digite um número entre 1 e {limite_maximo}.")
            except ValueError:
                print("Entrada inválida! Digite apenas números inteiros.")

        if chute == numero_secreto:
            print(f"\n🎉 PARABÉNS! Você acertou o número {numero_secreto} na {rodada}ª tentativa!")
            print(f"🏆 Pontuação final: {pontos} pontos.")
            break
        else:
            # Desconta pontos com base na distância do número secreto
            pontos_perdidos = abs(numero_secreto - chute) * 2
            pontos = max(0, pontos - pontos_perdidos)
            
            if chute > numero_secreto:
                print("📉 O número secreto é MENOR que o seu palpite.\n")
            else:
                print("📈 O número secreto é MAIOR que o seu palpite.\n")
                
            if rodada == tentativas:
                print(f"💀 Suas tentativas acabaram! O número secreto era {numero_secreto}.")
                print("Pontuação final: 0 pontos.")

def main():
    while True:
        jogar()
        jogar_novamente = input("\nDeseja jogar novamente? (s/n): ").strip().lower()
        if jogar_novamente != 's':
            print("\nObrigado por jogar! Até a próxima! 👋")
            time.sleep(1)
            break
        print("\n" * 2)

if __name__ == "__main__":
    main()