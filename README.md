# Avaliação Técnica  

🖥️ Tema Python.  

Questão número 3 de um desafio em Python.  

📋 **Entendendo o Desafio:**  
Utilizando a biblioteca `requests` do Python, criar um programa que consuma a API **Star Wars** [SWAPI](https://swapi.dev/).  

O programa deve:  
a) Consultar quais **personagens (people)** aparecem em **4 filmes ou mais**.  
b) Consultar quais **planetas (planets)** possuem **5 moradores (residents) ou mais**.  
c) Escrever os dados encontrados em **arquivos JSON** na raiz do projeto.  

✏️ **Entrada do Usuário:**  
O programa apresenta um **menu interativo** para o usuário escolher a consulta:  
- `1` → Personagens em 4 filmes ou mais.  
- `2` → Planetas com 5 ou mais moradores.  
 

📂 **Saída esperada:**  
- Arquivo `personagens.json` contendo os personagens filtrados.  
- Arquivo `planetas.json` contendo os planetas filtrados.  

⚙️ **Bibliotecas utilizadas:**  
- `requests` → para consumir a API.  
- `json` → para salvar os resultados formatados.  

🔗 **API utilizada:**
Originalmente, o projeto usaria a base oficial https://swapi.dev/.
No entanto, o certificado SSL desse domínio está expirado, resultando no erro:

requests.exceptions.SSLError: 
[SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: certificate has expired (_ssl.c:1000)

Para evitar esse problema e garantir que o programa funcione corretamente, foi utilizado o espelho (mirror) estável da API:

👉 https://swapi.py4e.com/api/

Esse endereço retorna os mesmos dados da SWAPI, mas com certificado válido, permitindo a execução sem erros.

🚀 **Execução:**  
Opção A — OnlineGDB (execução no navegador)

1- Abra o site: https://www.onlinegdb.com - (ambiente online para executar/depurar Python).

2- Apague o código padrão e cole o conteúdo de starwars.py.

3- Clique em Run para executar.

PS: No final do processo o arquivo .json irá abrrir automaticamente em uma segunda aba do console, podendo verifica o(s) resultado(s).

Opção B — Localmente (recomendado)

Instale o Python 3.

No terminal, dentro da pasta do projeto, rode:
```bash
Windows: python starwars.py
macOS / Linux: python3 starwars.py



## Autores

- [Purgano](https://github.com/Purgano)

