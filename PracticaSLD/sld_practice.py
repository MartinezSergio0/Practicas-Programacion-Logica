import json

# Cargar los datos desde el archivo hechos.json
with open("hechos.json", "r", encoding="utf-8") as f:
    data = json.load(f)

gastos = data["gastos"]
hechos_fic = data["personas"]

def sumar_gastos_recursivo(lista_gastos, tipo, gastos_dict, index=0, total_alta_media=0, total_baja=0):
    if index >= len(lista_gastos):
        return total_alta_media, total_baja

    gasto = lista_gastos[index]
    nombre = list(gasto.keys())[0]
    monto = gasto[nombre]
    prioridad = gastos_dict[tipo][nombre]

    if prioridad in ["alta", "media"]:
        total_alta_media += monto
    elif prioridad == "baja":
        total_baja += monto

    return sumar_gastos_recursivo(lista_gastos, tipo, gastos_dict, index + 1, total_alta_media, total_baja)
'''
la funcion sumar_gastos_recursivo se creo a partir de el siguente for:
    for tipo, lista_gastos in datos["gastos"].items(): 
        for gasto in lista_gastos: 
            nombre = list(gasto.keys())[0] 
            monto = gasto[nombre] 
            prioridad = gastos[tipo][nombre] 
            if prioridad in ["alta", "media"]: 
                total_alta_media += monto 
            elif prioridad == "baja": 
                total_baja += monto
'''


def requiere_ajuste(persona):
    datos = hechos_fic.get(persona, {})
    if not datos: return "sin datos" 
    ingresos = datos["ingresos"]
    gastos_totales = sum(list(gasto.values())[0] for categoria in datos["gastos"].values() for gasto in categoria)
    
    return ingresos < gastos_totales

def cumple_regla(persona):
    datos_persona = hechos_fic.get(persona, None)
    if not datos_persona:
        return f"{persona} no tiene datos"

    ingresos = datos_persona["ingresos"]
    ajuste = requiere_ajuste(persona)

    total_alta_media = 0
    total_baja = 0

    for tipo, lista_gastos in datos_persona["gastos"].items():
        alta_media, baja = sumar_gastos_recursivo(lista_gastos, tipo, gastos)
        total_alta_media += alta_media
        total_baja += baja

    limite_alta_media = ingresos * 0.5
    limite_baja = ingresos * 0.3

    if total_alta_media <= limite_alta_media and total_baja <= limite_baja:
        if not ajuste:
            return f"{persona} cumple la regla 50-30-20 y puede ahorrar {ingresos * 0.2:.2f}"
        else:
            return f"{persona} cumple la regla parcialmente (pero requiere ajuste)"
    else:
        return f"{persona} no cumple la regla 50-30-20"


if __name__ == "__main__":
    print('Juan requiere ajustes: ', requiere_ajuste("Juan"))
    print('Ana requiere ajustes: ', requiere_ajuste("Ana"))

    print(cumple_regla('Carlos'))
    print(cumple_regla('Juan'))
