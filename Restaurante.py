def restaurante():
    print("Bem-vindo ao Restaurante do Robert!")
    print("Temos as seguintes opções de pratos:")
    menu = {
        1: "Lasanha",
        2: "Pizza",
        3: "Hambúrguer",
        4: "Salada",
        5: "Sopa",
        6: "Suco"
    }

    for num, prato in menu.items():
        print(f"{num} - {prato}")

    try:
        escolha = int(input("\nDigite o número do prato que deseja pedir: "))
        if escolha in menu:
            print(f"\n Você pediu {menu[escolha]}. O pedido está sendo preparado...")
            print("Obrigado pela preferência, Volte sempre!")
        else:
            print("\n Opção inválida, tente novamente.")
    except ValueError:
        print("\n Entrada inválida, digite apenas o número do prato.")

restaurante()