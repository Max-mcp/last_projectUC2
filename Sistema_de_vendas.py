estoque_papelaria = {
    1: {"nome": "Caderno Universitário", "preco": 29.90, "quantidade": 25},
    2: {"nome": "Caneta Esferográfica", "preco": 3.50, "quantidade": 100},
    3: {"nome": "Lápis Preto HB", "preco": 2.00, "quantidade": 80},
    4: {"nome": "Borracha Branca", "preco": 2.50, "quantidade": 60},
    5: {"nome": "Marca-texto", "preco": 6.90, "quantidade": 40},
    6: {"nome": "Estojo Escolar", "preco": 24.90, "quantidade": 20},
    7: {"nome": "Mochila Escolar", "preco": 129.90, "quantidade": 10},
    8: {"nome": "Agenda Planner", "preco": 39.90, "quantidade": 15},
    9: {"nome": "Impressora Multifuncional", "preco": 899.90, "quantidade": 8},
    10: {"nome": "Cadeira de Escritório", "preco": 749.90, "quantidade": 6},
    11: {"nome": "Mesa para Escritório", "preco": 1299.90, "quantidade": 4},
    12: {"nome": "Notebook Lenovo", "preco": 3899.90, "quantidade": 5},
    13: {"nome": "Monitor 24 Polegadas", "preco": 999.90, "quantidade": 7},
    14: {"nome": "Fragmentadora de Papel", "preco": 649.90, "quantidade": 10},
    15: {"nome": "Plastificadora A4", "preco": 459.90, "quantidade": 12},
    16: {"nome": "Guilhotina Profissional", "preco": 599.90, "quantidade": 5},
    17: {"nome": "Projetor Multimídia", "preco": 2499.90, "quantidade": 3},
    18: {"nome": "Quadro Branco 120x90", "preco": 529.90, "quantidade": 8},
    19: {"nome": "Kit de Marcadores Profissionais", "preco": 399.90, "quantidade": 15},
    20: {"nome": "Calculadora Financeira", "preco": 319.90, "quantidade": 10}
}

carrinho = []

print("✏️" * 20)
print("        BEM-VINDO À PAPELARIA WELLSTORE")
print("✏️" * 20)

while True:
    print("\n--- MENU ---")
    print("[1] Visualizar Estoque")
    print("[2] Adicionar Item ao Carrinho")
    print("[3] Visualizar Carrinho")
    print("[4] Finalizar Compra")
    print("[0] Sair do Sistema")

    opcao = int(input("Escolha uma opção: "))

    if opcao == 1:
        print("\n--- ESTOQUE DA PAPELARIA ---")
        print(f"{"ID":<4} | {"PRODUTO":<25} | {"PREÇO":<10} | {"QTD"}")
        print("-" * 60)

        for id_produto, produto in estoque_papelaria.items():
            print(
                f"{id_produto:<4} | "
                f"{produto["nome"]:<25} | "
                f"R$ {produto["preco"]:<7.2f} | "
                f"{produto["quantidade"]}"
            )

    elif opcao == 2:
        print("\n--- ESTOQUE DA PAPELARIA ---")
        print(f"{"ID":<4} | {"PRODUTO":<25} | {"PREÇO":<10} | {"QTD"}")
        print("-" * 60)

        for id_produto, produto in estoque_papelaria.items():
            print(
                f"{id_produto:<4} | "
                f"{produto["nome"]:<25} | "
                f"R$ {produto["preco"]:<7.2f} | "
                f"{produto["quantidade"]}"
            )

        id_produto = int(input("\nDigite o ID do produto que deseja comprar: "))

        if id_produto in estoque_papelaria:
            quantidade = int(input(f"Quantas unidades de {estoque_papelaria[id_produto]["nome"]} você quer? "))

            if quantidade <= 0:
                print("Quantidade inválida!")

            elif quantidade <= estoque_papelaria[id_produto]["quantidade"]:
                item = {
                    "id": id_produto,
                    "nome": estoque_papelaria[id_produto]["nome"],
                    "preco": estoque_papelaria[id_produto]["preco"],
                    "quantidade": quantidade
                }

                carrinho.append(item)
                estoque_papelaria[id_produto]["quantidade"] -= quantidade

                print(f"✅ {quantidade}x {item["nome"]} adicionado ao carrinho!")

            else:
                print("Desculpe, não temos essa quantidade em estoque.")
        else:
            print("ID de produto não encontrado.")

    elif opcao == 3:
        print("\n--- SEU CARRINHO ---")

        if not carrinho:
            print("O carrinho está vazio.")
        else:
            subtotal = 0

            print(f"{"QTD":<5} | {"PRODUTO":<25} | {"VALOR UNIT.":<12} | {"TOTAL"}")
            print("-" * 70)

            for item in carrinho:
                total_item = item["preco"] * item["quantidade"]
                subtotal += total_item

                print(
                    f"{item["quantidade"]:<5} | "
                    f"{item["nome"]:<25} | "
                    f"R$ {item["preco"]:<9.2f} | "
                    f"R$ {total_item:.2f}"
                )

            print("-" * 70)
            print(f"Subtotal: R$ {subtotal:.2f}")

    elif opcao == 4:
        if not carrinho:
            print("\nNão é possível finalizar. O carrinho está vazio.")
        else:
            subtotal = 0

            for item in carrinho:
                subtotal += item["preco"] * item["quantidade"]

            desconto = 0

            cupom = input("\nDigite um cupom de desconto ou pressione ENTER para continuar: ").upper()

            if cupom == "DEV10":
                desconto = subtotal * 0.10
                print("Cupom DEV10 aplicado! Você ganhou 10% de desconto.")

            elif cupom == "DEV20":
                if subtotal > 500:
                    desconto = subtotal * 0.20
                    print("Cupom DEV20 aplicado! Você ganhou 20% de desconto.")
                else:
                    print("Cupom DEV20 é válido apenas para compras acima de R$ 500,00.")

            elif cupom :
                print("Cupom inválido. Nenhum desconto aplicado.")

            total_pagar = subtotal - desconto

            print("\n========== RESUMO DO PEDIDO ==========")
            print(f"Subtotal: R$ {subtotal:.2f}")
            print(f"Desconto: R$ {desconto:.2f}")
            print(f"Total a pagar: R$ {total_pagar:.2f}")

            confirmar = input("\nConfirmar pagamento? (S/N): ").upper()

            if confirmar == "S":
                print("\n✅ Compra realizada com sucesso!")
                print("Obrigado por comprar na Papelaria Criativa!")
                carrinho.clear()

            elif confirmar == "N":
                for item in carrinho:
                    estoque_papelaria[item["id"]]["quantidade"] += item["quantidade"]

                carrinho.clear()
                print("\nCompra cancelada.")
                print("Os produtos foram devolvidos ao estoque.")

            else:
                for item in carrinho:
                    estoque_papelaria[item["id"]]["quantidade"] += item["quantidade"]

                carrinho.clear()
                print("\nOpção inválida. Compra cancelada por segurança.")
                print("Os produtos foram devolvidos ao estoque.")

    elif opcao == 0:
        print("\nSistema encerrado. Até logo!")
        break

    else:
        print("\nOpção inválida. Tente novamente.")

