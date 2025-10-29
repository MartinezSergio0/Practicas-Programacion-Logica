# Practica SLD

**Equipo:** _Equipo de finanzas_

---

## Descripción general

En esta practica se implementa un evaluador financiero en Python que determina si una persona cumple la regla 50-30-20 o si requiera ajustes a partir de una base de conocimientos almacenada en un archivo JSON.

La regla 50-30-20 propone:

- 50 % del ingreso para gastos **esenciales** (alta/media prioridad),
- 30 % para gastos **opcionales o bajos**,
- 20 % destinado al **ahorro**.

Requiere ajustes:

- Evalua que los ingresos de la persona sean suficientes para al menos cubrir todos sus gastos

El programa analiza los datos las persona (ingresos y gastos), evalúa su distribución de gastos y muestra si cumple la regla o si requiere ajustes.

---

## Base de conocimientos

El archivo **hechos.json** contiene dos secciones principales:

1. **gastos**: define la prioridad de cada tipo de gasto.
2. **personas**: contiene los ingresos y gastos individuales de cada persona.

```json
{
    "gastos": {
        "fijos": {
            "renta": "alta",
            "electricidad": "alta",
            "telefono/internet": "media",
            "agua": "alta"
        },
        "variables": {
            "transporte": "media",
            "ropa": "baja",
            "entretenimiento": "baja",
            "comida": "alta"
        }
    },
    "personas": {
        "Juan": {
            "ingresos": 22700,
            "gastos": {
                "fijos": [
                    {"renta": 7500},
                    {"electricidad": 1200},
                    {"telefono/internet": 800},
                    {"agua": 600}
                ],
                "variables": [
                    {"transporte": 1500},
                    {"ropa": 700},
                    {"entretenimiento": 900},
                    {"comida": 3000}
                ]
            }
        },
        "Ana": { ... },
        "Carlos": { ... }
    }
}


```
