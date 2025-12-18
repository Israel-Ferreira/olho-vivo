import requests


def buscar_proposicao(sigla, numero, ano):
    url = f"https://legis.senado.leg.br/dadosabertos/votacao?sigla={sigla}&numero={numero}&ano={ano}&v=1"
    response = requests.get(url)
    data = response.json()
    
    return data[0]


def contabilizar_voto_por_partido(data):
    votos_por_partido = {}

    for voto in data["votos"]:
        partido = voto["siglaPartidoParlamentar"]
        
        if partido not in votos_por_partido:
            votos_por_partido[partido] = {"Sim": 0, "Não": 0, "Abstenção": 0}

        if voto["siglaVotoParlamentar"] == "Sim":
            votos_por_partido[partido]["Sim"] += 1
        elif voto["siglaVotoParlamentar"] == "Não":
            votos_por_partido[partido]["Não"] += 1
        elif voto["siglaVotoParlamentar"] == "Abstenção" or voto["siglaVotoParlamentar"] == "P-NRV":
            votos_por_partido[partido]["Abstenção"] += 1


    return votos_por_partido



def contabilizar_votos(data):
    votos =  {
        "Sim": 0,
        "Não": 0,
        "Abstenção": 0
    }

    for voto in data["votos"]:
        if voto["siglaVotoParlamentar"] == "Sim":
            votos["Sim"] += 1
        elif voto["siglaVotoParlamentar"] == "Não":
            votos["Não"] += 1
        elif voto["siglaVotoParlamentar"] == "Abstenção":
            votos["Abstenção"] += 1


    return votos


