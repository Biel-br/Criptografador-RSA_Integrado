import sympy
import math

def gerar_chaves(p, q):# Gerar chaves RSA a partir dos primos p e q

    n = p * q# Calcular n

    phi = (p - 1) * (q - 1)# Escolher um expoente e que seja coprimo com phi e geralmente é 65537
    
    e = 65537# Verificar se e é coprimo com phi, caso contrário escolher outro valor

    if math.gcd(e, phi) != 1:# Se 65537 não for coprimo, encontrar o próximo número ímpar que seja coprimo

        e = 3# Começar com o menor número ímpar

        while math.gcd(e, phi) != 1:# Incrementar e até encontrar um valor coprimo

            e += 2# Calcular o expoente d usando o inverso modular de e mod phi
            
    d = pow(e, -1, phi)# Retornar as chaves pública e privada

    return (n, e), (n, d)# Função para criptografar a mensagem usando a chave pública

def encrypt(mensagem_int, public_key):# Criptografar a mensagem convertida usando a chave pública

    n, e = public_key# Calcular a cifra usando a fórmula: C = M^e mod n

    return pow(mensagem_int, e, n)# Função para executar o módulo de criptografia

def executar_modulo_a():# Módulo A: Criptografar a mensagem
    print("=== MÓDULO A: CRIPTOGRAFAR ===")
    
    while True:
        opcao = input("Você quer inserir os numeros primos manualmente (1) ou gerar aleatoriamente (2)? ")
        
        if opcao == '1':
            try:
                p = int(input("Digite o primeiro número primo (p): "))
                q = int(input("Digite o segundo número primo (q): "))
            except ValueError:
                print("Erro: Você deve digitar apenas números inteiros. Tente novamente.\n")
                continue
            
            if not sympy.isprime(p) or not sympy.isprime(q):
                print("Erro: Os dois números devem ser primos. Tente novamente.\n")
                continue
            if p == q:
                print("Erro: p e q não podem ser iguais. Tente novamente.\n")
                continue
            break
                
        elif opcao == '2':
            print("Gerando numeros primos...")

            p = sympy.randprime(2**1023, 2**1024)# Gerar o primeiro primo p

            q = sympy.randprime(2**1023, 2**1024)# Gerar o segundo primo q, garantindo que seja diferente de p

            while p == q:# Se por acaso p e q forem iguais, gerar um novo q

                q = sympy.randprime(2**1023, 2**1024)# Gerar um novo primo q

            break 
            
        else:# Opção inválida, solicitar novamente
            print("Opção inválida. Por favor, digite 1 ou 2.\n")

    chave_publica, chave_privada = gerar_chaves(p, q)# Gerar as chaves pública e privada a partir dos primos p e q

    n, e = chave_publica# Desestruturar a chave pública para obter n e e

    _, d = chave_privada# Desestruturar a chave privada para obter d (n é o mesmo para ambas as chaves)
    
    print("\n--- CHAVES GERADAS ---")# Exibir as chaves geradas para o usuário

    print(f"Chave Pública (n, e):\n n = {n}\n e = {e}")# Exibir a chave pública

    print(f"Chave Privada (n, d):\n n = {n}\n d = {d}\n")# Exibir a chave privada (n e d) para o usuário

    print("GUARDE SUA CHAVE PRIVADA PARA DECIFRAR A MENSAGEM DEPOIS!\n")# Solicitar ao usuário que insira a mensagem clara para criptografar, convertê-la para um inteiro e garantir que seja menor que n

    while True:# Loop para garantir que a mensagem seja válida e possa ser criptografada

        mensagem = input("Digite a mensagem para criptografar: ")# Solicitar ao usuário que insira a mensagem clara para criptografar

        mensagem_convertida = int.from_bytes(mensagem.encode('utf-8'), 'big')# Converter a mensagem para um inteiro usando UTF-8 e big-endian

        if mensagem_convertida >= n:# Verificar se a mensagem convertida é menor que n, caso contrário solicitar uma mensagem menor

            print(f"Erro: A mensagem é grande demais para o 'n' gerado. Tente uma mensagem menor.\n")
            continue# Solicitar uma nova mensagem
        break

    cifra = encrypt(mensagem_convertida, chave_publica) # Criptografar a mensagem convertida usando a chave pública e obter a cifra resultante
    
    nome_arquivo = "mensagem_cifrada.rsa"# Definir o nome do arquivo onde a cifra será salva

    with open(nome_arquivo, "w") as f:# Abrir um arquivo de texto para escrever a cifra resultante da criptografia

        f.write(str(cifra))# Salvar a cifra em um arquivo de texto para que possa ser decifrada posteriormente usando a chave privada
        
    print(f"\nSucesso! Mensagem criptografada e salva no arquivo '{nome_arquivo}'.")# Informar ao usuário que a mensagem foi criptografada e salva em um arquivo

if __name__ == "__main__":
    executar_modulo_a()