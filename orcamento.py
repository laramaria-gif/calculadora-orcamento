def mostrar_menu():
    print("\n=== CALCULADORA DE ORÇAMENTO ===")
    print("1 - Adicionar receita")
    print("2 - Adicionar despesa")
    print("3 - Ver saldo")
    print("4 - Resumo de despesas por categoria")
    print("5 - Sair")


def ler_texto(mensagem):
    while True:
        texto = input(mensagem).strip()
        if texto:
            return texto
        print("Este campo não pode ficar vazio.")


def ler_valor(mensagem):
    while True:
        texto = input(mensagem).strip().replace(",", ".")
        try:
            valor = float(texto)
        except ValueError:
            print("Valor inválido. Digite apenas números, por exemplo 25.50")
            continue
        if valor <= 0:
            print("O valor deve ser maior que zero.")
            continue
        return valor


def adicionar_transacao(transacoes, tipo):
    descricao = ler_texto("Descrição: ")
    if tipo == "despesa":
        categoria = ler_texto("Categoria (ex: moradia, alimentação, lazer): ").lower()
    else:
        categoria = "receita"
    valor = ler_valor("Valor (R$): ")

    transacao = {
        "tipo": tipo,
        "descricao": descricao,
        "categoria": categoria,
        "valor": valor,
    }
    transacoes.append(transacao)
    print(f"{tipo.capitalize()} registrada com sucesso!")

def calcular_saldo(transacoes):
    total_receitas = 0
    total_despesas = 0
    for transacao in transacoes:
        if transacao["tipo"] == "receita":
            total_receitas += transacao["valor"]
        else:
            total_despesas += transacao["valor"]
    return total_receitas, total_despesas, total_receitas - total_despesas


def mostrar_saldo(transacoes):
    receitas, despesas, saldo = calcular_saldo(transacoes)
    print(f"\nReceitas: R$ {receitas:.2f}")
    print(f"Despesas: R$ {despesas:.2f}")
    print(f"Saldo:    R$ {saldo:.2f}")


def resumo_por_categoria(transacoes):
    totais = {}
    for transacao in transacoes:
        if transacao["tipo"] == "despesa":
            categoria = transacao["categoria"]
            totais[categoria] = totais.get(categoria, 0) + transacao["valor"]

    if not totais:
        print("\nNenhuma despesa registrada ainda.")
        return

    print("\n--- Despesas por categoria ---")
    for categoria, total in totais.items():
        print(f"{categoria}: R$ {total:.2f}")


def main():
    transacoes = []

    while True:
        mostrar_menu()
        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            adicionar_transacao(transacoes, "receita")
        elif opcao == "2":
            adicionar_transacao(transacoes, "despesa")
        elif opcao == "3":
            mostrar_saldo(transacoes)
        elif opcao == "4":
            resumo_por_categoria(transacoes)
        elif opcao == "5":
            print("Até logo!")
            break
        else:
            print("Opção inválida. Escolha um número de 1 a 5.")


if __name__ == "__main__":
    main()