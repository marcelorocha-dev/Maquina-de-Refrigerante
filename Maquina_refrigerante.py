# maquina_refrigerante.py
# Máquina de Refrigerante - Aceita PIX e Cartão
# Código limpo, simples e com tratamento de erros

PRODUTOS = {
    "1": {"nome": "Coca-Cola", "preco": 6.50, "estoque": 10},
    "2": {"nome": "Guaraná Antarctica", "preco": 5.90, "estoque": 8},
    "3": {"nome": "Fanta Laranja", "preco": 5.50, "estoque": 7},
    "4": {"nome": "Sprite", "preco": 5.50, "estoque": 6},
    "5": {"nome": "Água Mineral", "preco": 3.50, "estoque": 12},
}

def perguntar_sim_nao(mensagem):
    while True:
        resposta = input(mensagem).strip().upper()
        if resposta in ("S", "N"):
            return resposta == "S"
        print("❌ Digite apenas 'S' para Sim ou 'N' para Não.")

def mostrar_menu():
    print("\n" + "=" * 50)
    print("       MÁQUINA DE REFRIGERANTE")
    print("         PIX  |  CARTÃO")
    print("=" * 50)
    print(f"{'Cód':<5} {'Produto':<22} {'Preço':>8} {'Estoque':>8}")
    print("-" * 50)
    for codigo, produto in PRODUTOS.items():
        print(f"{codigo:<5} {produto['nome']:<22} R$ {produto['preco']:>5.2f} {produto['estoque']:>8}")
    print("-" * 50)
    print("0 - Cancelar / Sair")
    print("=" * 50)

def escolher_produto():
    while True:
        mostrar_menu()
        escolha = input("\nDigite o código do produto: ").strip()

        if escolha == "0":
            return None

        if escolha not in PRODUTOS:
            print("❌ Código inválido. Tente novamente.")
            continue

        produto = PRODUTOS[escolha]

        if produto["estoque"] <= 0:
            print(f"❌ {produto['nome']} está esgotado.")
            continue

        return produto

def escolher_forma_pagamento():
    while True:
        print("\nFormas de pagamento disponíveis:")
        print("1 - PIX")
        print("2 - Cartão (Crédito/Débito)")
        print("0 - Cancelar")

        opcao = input("Escolha a forma de pagamento: ").strip()

        if opcao == "1":
            return "PIX"
        elif opcao == "2":
            return "CARTÃO"
        elif opcao == "0":
            return None
        else:
            print("❌ Opção inválida. Digite 1, 2 ou 0.")

def processar_pix(valor):
    print("\n" + "-" * 45)
    print("💳 PAGAMENTO VIA PIX")
    print("-" * 45)
    print(f"Valor: R$ {valor:.2f}")
    print("Chave PIX: maquina.refrigerante@pix.com.br")
    print("QR Code: [simulado]")
    print("-" * 45)

    while True:
        status = input("Digite 'PAGO' para confirmar ou 'CANCELAR': ").strip().upper()
        if status == "PAGO":
            return True
        elif status == "CANCELAR":
            return False
        else:
            print("❌ Digite apenas 'PAGO' ou 'CANCELAR'.")

def processar_cartao(valor):
    print("\n" + "-" * 45)
    print("💳 PAGAMENTO VIA CARTÃO")
    print("-" * 45)
    print(f"Valor: R$ {valor:.2f}")
    print("Insira ou aproxime o cartão...")
    print("-" * 45)

    while True:
        status = input("Digite 'APROVADO' para confirmar ou 'CANCELAR': ").strip().upper()
        if status == "APROVADO":
            return True
        elif status == "CANCELAR":
            return False
        else:
            print("❌ Digite apenas 'APROVADO' ou 'CANCELAR'.")

def dispensar_produto(produto):
    produto["estoque"] -= 1
    print("\n" + "=" * 50)
    print(f"✅ Produto dispensado: {produto['nome']}")
    print(f"Estoque restante: {produto['estoque']}")
    print("=" * 50)
    print("Obrigado pela compra! 🥤")

def main():
    print("Máquina de Refrigerante iniciada.")
    print("Formas de pagamento: PIX e Cartão")

    while True:
        if all(p["estoque"] == 0 for p in PRODUTOS.values()):
            print("\n⚠️ Todos os produtos estão esgotados! Máquina encerrada.")
            break

        produto = escolher_produto()
        if produto is None:
            print("\nOperação cancelada. Até logo!")
            break

        print(f"\nVocê selecionou: {produto['nome']} - R$ {produto['preco']:.2f}")

        if not perguntar_sim_nao("Confirmar compra? (S/N): "):
            print("Compra cancelada.")
            continue

        forma = escolher_forma_pagamento()
        if forma is None:
            print("Pagamento cancelado.")
            continue

        if forma == "PIX":
            pagamento_ok = processar_pix(produto["preco"])
        else:
            pagamento_ok = processar_cartao(produto["preco"])

        if pagamento_ok:
            dispensar_produto(produto)
        else:
            print("\n❌ Pagamento cancelado. Nenhuma cobrança foi realizada.")

        if not perguntar_sim_nao("\nDeseja fazer outra compra? (S/N): "):
            print("\nObrigado por usar a máquina. Até a próxima!")
            break

if __name__ == "__main__":
    main()
