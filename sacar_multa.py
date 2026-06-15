# Aqui deberia trabajar usted (si, usted)

from funciones import datos_dia, obtener_comunas_de_Chile, obtener_regiones_de_Chile

def noche(hora, minuto, segundo):
    data_de_hoy = datos_dia(latitud, longitud)
    try:
        hora_salida_sol = int(data_de_hoy["results"]["sunrise"].split("T")[1].split(":")[0])
        minuto_salida_sol = int(data_de_hoy["results"]["sunrise"].split("T")[1].split(":")[1])
        segundo_salida_sol = int(data_de_hoy["results"]["sunrise"].split("T")[1].split(":")[2].split("-")[0])
        
        hora_puesta_sol = int(data_de_hoy["results"]["sunset"].split("T")[1].split(":")[0])
        minuto_puesta_sol = int(data_de_hoy["results"]["sunset"].split("T")[1].split(":")[1])
        segundo_puesta_sol = int(data_de_hoy["results"]["sunset"].split("T")[1].split(":")[2].split("-")[0])
    except KeyError:
        print("Error al obtener los datos del día. Verifique la latitud y longitud.")
        raise Exception("Datos del día no disponibles.")
    if hora > hora_salida_sol and hora < hora_puesta_sol:
        return False
    elif hora == hora_salida_sol:
        if minuto > minuto_salida_sol:
            return False
        elif minuto == minuto_salida_sol:
            if segundo >= segundo_salida_sol:
                return False
    elif hora == hora_puesta_sol:
        if minuto < minuto_puesta_sol:
            return False
        elif minuto == minuto_puesta_sol:
            if segundo <= segundo_puesta_sol:
                return False
    return True

def ingresar_entero_positivo(mensaje):
    while True:
        try:
            valor = int(input(mensaje))
            if valor < 0:
                print("Por favor, ingrese un número entero positivo.")
                continue
            return valor
        except ValueError:
            print("Entrada no válida. Por favor, ingrese un número entero.")



nombre_comuna = input("Ingrese la comuna: ")

# Obtenemos datos de la comuna
comunas = obtener_comunas_de_Chile()

for comuna in comunas:
    if comuna["nombre"].lower() == nombre_comuna.lower():
        latitud = float(comuna["latitud"])
        longitud = float(comuna["longitud"])
        region_id = comuna["region_id"]
        break
else:
    print("Comuna no valida.")
    raise Exception("Comuna no encontrada.")

# Buscamos la multa base de la region a la que pertenece la comuna
regiones = obtener_regiones_de_Chile()

for region in regiones:
    if region["region_id"] == region_id:
        multa_base = int(region["multa_base"])
        break


# Ahora tenemos que hacernos cargo del agravante de la noche.

hora = ingresar_entero_positivo("Ingrese la hora: ")
minuto = ingresar_entero_positivo("Ingrese el minuto: ")
segundo = ingresar_entero_positivo("Ingrese el segundo: ")

if noche(hora, minuto, segundo):
    multa_final = multa_base + 10000
else:
    multa_final = multa_base
print("corresponde una multa de: ", multa_final)


