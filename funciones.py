import requests

# Retorna una lista de diccionarios con las siguientes claves: "comuna_id", "region_id", "nombre", "latitud", "longitud"
def obtener_comunas_de_Chile():
    file = open("comunas.csv", "r")
    keys = []
    
    comunas = []
    for line in file:
        dic = {}
        if not keys:
            keys = line.strip().split(",")
        else:
            for i in range(len(keys)):
                dic[keys[i]] = line.strip().split(",")[i]
            comunas.append(dic)
    return comunas

# Retorna una lista de diccionarios con las siguientes claves: "region_id", "nombre", "multa_base"
def obtener_regiones_de_Chile():
    file = open("regiones.csv", "r")
    keys = []
    regiones = []
    
    for line in file:
        dic = {}
        if not keys:
            keys = line.strip().split(",")
        else:
            for i in range(len(keys)):
                dic[keys[i]] = line.strip().split(",")[i]
            regiones.append(dic)
    return regiones

def datos_dia(latitude,longitude):
    url = f"https://api.sunrise-sunset.org/json?lat={latitude}&lng={longitude}&formatted=0&tzid=America/Santiago"
    response = requests.get(url)
    return response.json()

if __name__ == "__main__":
    dia = datos_dia(-33.4489, -70.6693)
    #print(type(dia))
    #print(dia)
    #print(obtener_comunas_de_Chile())
    #print(obtener_regiones_de_Chile())

