import random
import os
 
jogadas = {
    "r": "pedra🪨",
    "p": "papel🧻",
    "t": "tesoura✂️",
    "l": "lagarto🦎",
    "s": "spock🖖"
}
jogadinhas = ["r", "p", "t", "l", "s"]

def projetinhocariani():

    print("==================================================================")
    print("==== Bem-vindo ao jogo Pedra, Papel, Tesoura, Lagarto, Spock! ====")
    print("==================================================================")
    print("")
    tipo_de_jogo = input("Melhor de 3 (3) ou melhor de 5 (5)? ")
    empate = "⚪ Empate!"
    ganhou = "🟢 Você ganhou!"
    perdeu = "🔴 O computador ganhou!"
    vitorias_usuario = 0
    vitorias_computador = 0

    # Verifica a vitoria
    def venceu(u, c):
        return (
            (u == "t" and c in ["p", "l"]) or
            (u == "p" and c in ["r", "s"]) or
            (u == "r" and c in ["t", "l"]) or
            (u == "l" and c in ["s", "p"]) or
            (u == "s" and c in ["t", "r"])
        )

    # Melhor de 3
    if tipo_de_jogo == "3":
        while vitorias_usuario < 2 and vitorias_computador < 2:
            usuario = input("Escolha pedra🪨 (r), papel🧻 (p), tesoura✂️ (t), lagarto🦎 (l) ou spock🖖 (s): ").lower()
            computador = random.choice(jogadinhas)
            print("O computador escolheu:", jogadas[computador])
            if usuario in jogadinhas:
                if usuario == computador:
                    print("")
                    print(empate)
                    print("")
                elif venceu(usuario, computador):
                    print("")
                    print(ganhou)
                    print("")
                    vitorias_usuario += 1
                else:
                    print(perdeu)
                    vitorias_computador += 1
                print("")
                print("=============================")
                print("=== Computador", vitorias_computador, "-", vitorias_usuario, "Você ===" )
                print("=============================")
                print("")
            else:
                print("Jogada inválida! Tente novamente.")
                continue
            if vitorias_usuario == 2:
                print("\n🎉 Você venceu o jogo! 🎉")
                print("Queres jogar outra vez? (s/n)")
                if input().lower() == "s":
                    return projetinhocariani()
                else:
                    print("Obrigado por jogar!")
                    break
            elif vitorias_computador == 2:
                print("\n💀 O computador venceu o jogo! 💀")
                print("Queres jogar outra vez? (s/n)")
                if input().lower() == "s":
                    os.system("cls" if os.name == "nt" else "clear")
                    return projetinhocariani()
                else:
                    os.system("cls" if os.name == "nt" else "clear")
                    print("Obrigado por jogar!")
                    break
    # Melhor de 5
    elif tipo_de_jogo == "5":
        while vitorias_usuario < 3 and vitorias_computador < 3:
            usuario = input("Escolha pedra🪨 (r), papel🧻 (p), tesoura✂️ (t), lagarto🦎 (l) ou spock🖖 (s): ").lower()
            computador = random.choice(jogadinhas)
            print("O computador escolheu:", jogadas[computador])
            if usuario in jogadinhas:
                if usuario == computador:
                    print("")
                    print(empate)
                    print("")
                elif venceu(usuario, computador):
                    print("")
                    print(ganhou)
                    print("")
                    vitorias_usuario += 1
                else:
                    print(perdeu)
                    vitorias_computador += 1
                print("")
                print("=============================")
                print("=== Computador", vitorias_computador, "-", vitorias_usuario, "Você ===" )
                print("=============================")
                print("")
            else:
                print("Jogada inválida! Tente novamente.")
                continue
            if vitorias_usuario == 3:
                print("\n🎉 Você venceu o jogo! 🎉")
                print("Queres jogar outra vez? (s/n)")
                if input().lower() == "s":
                    return projetinhocariani()
                else:
                    print("Obrigado por jogar!")
                    break
            elif vitorias_computador == 3:
                print("\n💀 O computador venceu o jogo! 💀")
                print("Queres jogar outra vez? (s/n)")
                if input().lower() == "s":
                    os.system("cls" if os.name == "nt" else "clear")
                    return projetinhocariani()
                else:
                    os.system("cls" if os.name == "nt" else "clear")
                    print("Obrigado por jogar!")
                    break
    else:
        os.system("cls" if os.name == "nt" else "clear")
        print("Tipo de jogo inválido!")
        return projetinhocariani()
 
jogao = projetinhocariani()

