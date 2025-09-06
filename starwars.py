import requests
import json

BASE_URL = "https://swapi.py4e.com/api/"
# O certificado usado pelo domínio https://swapi.dev/ está expirado 


def get_data(endpoint):
    #Função auxiliar para pegar todos os dados de uma rota da API (com paginação).
    results = []
    url = BASE_URL + endpoint
    while url:
        response = requests.get(url)
        if response.status_code != 200:
            print(f"Erro ao acessar {url}")
            break
        data = response.json()
        results.extend(data.get("results", []))
        url = data.get("next")  # próxima página (se existir)
    return results


def personagens_em_4_filmes_ou_mais():
    people = get_data("people/") #obtenha todos os recursos das pessoas
    personagens = []
    for p in people:
        if len(p.get("films", [])) >= 4: #verifica a condição 
            personagens.append({
                "name": p["name"],
                "films_count": len(p["films"]), #len = retorna o número de itens
                "films": p["films"]
            })
    return personagens


def planetas_com_5_residentes_ou_mais():
    planets = get_data("planets/") #Obtenha todos os recursos dos planetas
    planetas = []
    for pl in planets:
        if len(pl.get("residents", [])) >= 5: #verifica a condição
            planetas.append({
                "name": pl["name"],
                "residents_count": len(pl["residents"]),#len = retorna o número de itens
                "residents": pl["residents"]
            })
    return planetas


def salvar_json(nome_arquivo, dados):
    with open(nome_arquivo, "w", encoding="utf-8") as f:
        json.dump(dados, f, indent=4, ensure_ascii=False)


if __name__ == "__main__":
    print("=== Desafio Star Wars API ===")
    print("Escolha uma opção:")
    print("1 - Consultar personagens que aparecem em 4 ou mais filmes")
    print("2 - Consultar planetas com 5 ou mais moradores")
    

    opcao = input("Digite sua opção (1 ou 2): ")

    if opcao == "1":
        resultado = personagens_em_4_filmes_ou_mais()
        salvar_json("personagens.json", resultado)
        print("Arquivo 'personagens.json' gerado com sucesso!")

    elif opcao == "2":
        resultado = planetas_com_5_residentes_ou_mais()
        salvar_json("planetas.json", resultado)
        print("Arquivo 'planetas.json' gerado com sucesso!")

    else:
        print("Opção inválida. Encerrando...")