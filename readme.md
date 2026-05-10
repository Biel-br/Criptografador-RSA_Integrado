# Criptografador RSA - Educacional

Projeto acadêmico desenvolvido para a instituição Centro Paula Souza, com o objetivo de implementar os fundamentos do algoritmo de criptografia assimétrica RSA. O sistema cumpre os requisitos de desenvolvimento de software educacional, com manipulação de inteiros grandes e sem o uso de bibliotecas RSA prontas.

Nesta versão específica, implementamos um arquivo `main.py` que funciona como um menu centralizador para facilitar os testes e a navegação. No entanto, a regra de separação foi mantida: as lógicas matemáticas e estruturais continuam estritamente divididas nos módulos independentes.

## Integrantes e Divisão de Tarefas

* **Gabriel Reis de Souza**: Desenvolvimento da lógica central (aritmética modular) e arquitetura do gerador de chaves.
* **Davi Cirilo**: Desenvolvimento do Módulo A (conversão de string para inteiros grandes e interface de criptografia).
* **Rodrigo de Azevedo**: Desenvolvimento do Módulo B (reconstrução de bytes para UTF-8 e interface de decifragem).
* **Daniel Fredi**: Implementação das validações matemáticas, integração da biblioteca `sympy` e testes de mesa.

---

## Arquitetura e Explicação dos Módulos

O projeto foi construído para demonstrar cada etapa da matemática criptográfica. A seguir, o detalhamento do funcionamento.

### Interface Central (`main.py`)
Atua apenas como um menu interativo no terminal. Ele importa as funções principais de cada módulo, permitindo que o usuário escolha o que deseja fazer sem precisar digitar comandos diferentes no terminal, repassando a execução para os arquivos corretos.

### Módulo A - Geração de Chaves e Criptografia (`criptografar.py`)
Este módulo é responsável por preparar as chaves e ofuscar a mensagem original. Ele opera nas seguintes etapas lógicas:

1. Escolha/Geração e Validação de Primos: O usuário pode inserir os primos `p` e `q` manualmente (validados via `sympy.isprime`) ou solicitar a geração de primos criptograficamente seguros de 1024 bits (via `sympy.randprime`). O sistema rejeita entradas não-primas ou repetidas.
2. Geração do Par de Chaves: 
   * Calcula-se o módulo n = p * q.
   * Calcula-se a Função Totiente de Euler phi(n) = (p-1) * (q-1).
   * Define-se o expoente público `e` garantindo que seja coprimo de phi(n).
   * Calcula-se o inverso multiplicativo `d`, onde (d * e) mod phi(n) = 1.
3. Conversão de Dados: A mensagem de texto claro é codificada em UTF-8 e transformada em um número inteiro contínuo, pois o RSA não opera com texto bruto.
4. Cifragem e Persistência: Aplica-se a fórmula C = M^e mod n. O número resultante é gravado no arquivo de saída `.rsa`.

### Módulo B - Decifragem (`decifrador.py`)
Este módulo reverte o processo criptográfico, exigindo apenas a cifra e a chave privada.

1. Leitura da Cifra: O script lê o conteúdo do arquivo `.rsa`, tratando-o novamente como um inteiro.
2. Exponenciação Modular: O usuário fornece a Chave Privada (n, d). O sistema aplica a fórmula de decifragem M = C^d mod n. 
3. Reconstrução do Texto (UTF-8): O número resultante equivale aos bytes originais da mensagem. O sistema converte esse inteiro longo de volta para um array de bytes e decodifica usando UTF-8, revelando o texto original.

---

## Declaração de Autoria e Integridade Acadêmica

Declaramos que o código-fonte central do algoritmo RSA (cálculo de n, função totiente, exponenciação modular e inverso multiplicativo) é inteiramente autoral. 

Nenhuma implementação pronta de RSA (como PyCryptodome ou biblioteca rsa) foi utilizada, seguindo rigorosamente as diretrizes de integridade do edital.

Bibliotecas de suporte permitidas utilizadas (com citação):
* `sympy`: Utilizada exclusivamente para utilidades matemáticas permitidas. Especificamente para a validação matemática de primalidade (`isprime`) e a geração de primos seguros (`randprime`).
* `math`: Biblioteca nativa do Python, utilizada apenas para o cálculo do Máximo Divisor Comum (`math.gcd`).

## Pré-requisitos e Instalação

1. Certifique-se de ter o Python 3.8 ou superior instalado.
2. Instale as dependências necessárias utilizando o arquivo `requirements.txt`:
```bash
pip install -r requirements.txt
---
```
### Como Executar

Para rodar a versão integrada com o menu de navegação, execute o comando abaixo e siga as instruções na tela:

```Bash

python main.py

Caso deseje testar a execução isolada de cada módulo diretamente (sem passar pelo menu integrado), os comandos individuais continuam operacionais:

Para apenas gerar chaves e criptografar:
```Bash

python criptografar.py

Para apenas decifrar uma mensagem:

```Bash

python decifrador.py