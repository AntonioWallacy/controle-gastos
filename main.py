import json

def mostrar_menu():
    print("\n=== Controle de Gastos ===")
    print("1. Adicionar receita")
    print("2. Adicionar despesa")
    print("3. Visualizar saldo")
    print("4. Listar lançamentos")
    print("0. Sair")

def pedir_valor():
    while True:
        try:
            texto = input("Valor: ")
            valor = texto.replace(",", ".")
            valor = float(valor)
            return valor
        except ValueError:
            print("Valor Inválido.")
def pedir_lancamento(tipo):
    descricao = input("Descrição: ")
    valor = pedir_valor()
    categoria = input("Categoria: ")

    return {
        "tipo": tipo,
        "descricao": descricao,
        "valor": valor,
        "categoria": categoria
    }

def calcular_saldo(lancamentos):
    receitas = sum(l["valor"] for l in lancamentos if l["tipo"] == "receita")
    despesas = sum(l["valor"] for l in lancamentos if l["tipo"] == "despesa")
    return receitas - despesas

def listar_lancamentos(lancamentos):
    if not lancamentos:
        print("\nNenhum lançamento registrado.")
        return
    for l in lancamentos:
        print(f"{l['tipo'].capitalize()}: {l['descricao']} - R$ {l['valor']:.2f} (Categoria: {l['categoria']})")
def salvar_dados(lancamentos):
    with open("dados.json", "w", encoding="utf-8") as arquivo:
        json.dump(lancamentos, arquivo, indent=4, ensure_ascii=False)

def main():

    lancamentos = []
    while True:
        mostrar_menu()
        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            lancamentos.append(pedir_lancamento("receita"))
            salvar_dados(lancamentos)
            print("\nReceita adicionada com sucesso!")
        elif opcao == "2":
            lancamentos.append(pedir_lancamento("despesa"))
            salvar_dados(lancamentos)
            print("\nDespesa adicionada com sucesso!")
        elif opcao == "3":
            saldo = calcular_saldo(lancamentos)
            print(f"\nSaldo atual: R$ {saldo:.2f}")
        elif opcao == "4":
            listar_lancamentos(lancamentos)
        elif opcao == "0":
            print("Você escolheu sair. Até logo!")
            break
        else:
            print("Opção inválida. Tente novamente.")

if __name__ == "__main__":
    main()
    
