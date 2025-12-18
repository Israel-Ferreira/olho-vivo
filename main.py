from src.services.senado_api_service import buscar_proposicao, contabilizar_votos, contabilizar_voto_por_partido

import json


if __name__ == "__main__":
    proposicao = input("Informe a proposição que deseja procurar (Exemplo: PL 3.824/2023): ")

    sigla_proposicao = proposicao.split(" ")[0]
    numero_proposicao = proposicao.split(" ")[1].split("/")[0]
    ano_proposicao = proposicao.split(" ")[1].split("/")[-1]

    dados = buscar_proposicao(sigla_proposicao, numero_proposicao, ano_proposicao)


    print(f"Ementa: {dados['ementa']}")

    votos = contabilizar_votos(dados)
    print(votos)

    votos_por_partido = contabilizar_voto_por_partido(dados)

    
    with open(f"votos_por_partido_{sigla_proposicao}_{numero_proposicao}_{ano_proposicao}.json", "w") as f:
        json.dump(votos_por_partido, f, indent=4, ensure_ascii=False)

