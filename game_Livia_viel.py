import random

def mostrar_status(vida, pontos):
    print(f"\n📊 Vida: {vida} | Pontos: {pontos}\n")

def batalha(vida, pontos):
    print("⚔ Você encontrou um inimigo!")
    acao = input("Deseja lutar (L) ou fugir (F)? ").upper()

    if acao == "L":
        resultado = random.randint(0,1)
        if resultado == 1:
            print("🎉 Você venceu a batalha!")
            pontos += 10
        else:
            print("💥 Você perdeu a batalha...")
            vida -= 10
    else:
        print("🏃 Você fugiu, mas perdeu 2 pontos.")
        pontos -= 2

    return vida, pontos

def encontrar_item(vida, pontos):
    print("🎁 Você encontrou uma poção!")
    vida += 5
    pontos += 5
    return vida, pontos

def descansar(vida, pontos):
    print("😴 Você descansou e recuperou vida.")
    vida += 3
    return vida, pontos

def jogo():
    print("🌲 Bem-vindo à Floresta Misteriosa!")
    nome = input("Digite seu nome: ")

    vida = 20
    pontos = 0

    while vida > 0 and pontos < 50:
        mostrar_status(vida, pontos)
        
        print("Escolha uma ação:")
        print("1 - Explorar")
        print("2 - Descansar")
        print("3 - Sair do jogo")
        escolha = input("Opção: ")

        if escolha == "1":
            evento = random.randint(1,2)
            if evento == 1:
                vida, pontos = batalha(vida, pontos)
            else:
                vida, pontos = encontrar_item(vida, pontos)

        elif escolha == "2":
            vida, pontos = descansar(vida, pontos)

        elif escolha == "3":
            print("👋 Saindo do jogo...")
            break
        else:
            print("Opção inválida!")

    print("\n🏁 FIM DO JOGO")
    if pontos >= 50:
        print("🎉 Parabéns! Você encontrou o tesouro!")
    elif vida <= 0:
        print("💀 Você perdeu toda a vida...")
    print("Obrigado por jogar!")

# Inicia o jogo
jogo()
