from criptografar import executar_modulo_a
from decifrador import executar_modulo_b

def menu_principal():
    print("=" * 45)
    print("   CRIPTOGRAFADOR RSA - VERSÃO INTEGRADA")
    print("=" * 45)
    
    while True:
        print("\nO que você deseja fazer?")
        print("1 - Criptografar uma mensagem (Módulo A)")
        print("2 - Descriptografar uma mensagem (Módulo B)")
        print("3 - Sair")
        
        escolha = input("\nEscolha uma opção (1, 2 ou 3): ")
        
        if escolha == '1':
            print("\n" + "-"*45)
            executar_modulo_a()
            print("-"*45)
            
        elif escolha == '2':
            print("\n" + "-"*45)
            executar_modulo_b()
            print("-"*45)
            
        elif escolha == '3':
            print("\nEncerrando o sistema. Até mais!")
            break
            
        else:
            print("\nOpção inválida. Por favor, digite 1, 2 ou 3.")

if __name__ == "__main__":
    menu_principal()