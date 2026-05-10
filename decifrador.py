def decrypt(cifra, private_key):# Função para decifrar a mensagem usando a chave privada

    n, d = private_key# Desestruturar a chave privada para obter n e d

    return pow(cifra, d, n)# Calcular a mensagem original usando a fórmula: M = C^d mod n

def executar_modulo_b():# Módulo B: Decifrar a mensagem
    print("=== MÓDULO B: DECIFRAR ===")
    
    try:# Solicitar ao usuário as chaves e o arquivo cifrado para realizar a decifragem

        n = int(input("Digite o módulo 'n' da chave privada: "))
        d = int(input("Digite o expoente 'd' da chave privada: "))

        chave_privada = (n, d)# Criar a tupla da chave privada a partir dos valores fornecidos pelo usuário
        
        nome_arquivo = input("Digite o nome do arquivo cifrado (ex: mensagem_cifrada.rsa): ")

        with open(nome_arquivo, "r") as f:# Abrir o arquivo cifrado para leitura

            cifra = int(f.read().strip())# Ler a cifra do arquivo e convertê-la para um número inteiro
            
        print("\nProcessando decifragem...")
        
        mensagem_int = decrypt(cifra, chave_privada)# Decifrar a mensagem usando a função decrypt e a chave privada fornecida pelo usuário
        
        bytes_mensagem = mensagem_int.to_bytes((mensagem_int.bit_length() + 7) // 8, 'big')# Converter o número inteiro da mensagem de volta para bytes

        texto_claro = bytes_mensagem.decode('utf-8')# Decodificar os bytes da mensagem para obter o texto claro original em UTF-8
        
        print("\n--- RESULTADO ---")
        print(f"Mensagem original: {texto_claro}")
        print("-----------------")
        
    except FileNotFoundError:# Tratar o caso em que o arquivo cifrado não é encontrado
        print(f"Erro: O arquivo '{nome_arquivo}' não foi encontrado.")
    except ValueError:
        print("Erro: As chaves e a cifra devem ser números inteiros válidos.")
    except UnicodeDecodeError:
        print("Erro: Falha ao decodificar. A chave privada está incorreta ou o arquivo foi corrompido.")
    except Exception as erro:# Tratar qualquer outro erro inesperado que possa ocorrer durante o processo de decifragem
        print(f"Erro inesperado: {erro}")

if __name__ == "__main__":# Permitir que o módulo seja executado diretamente para testar a funcionalidade de decifragem
    executar_modulo_b()