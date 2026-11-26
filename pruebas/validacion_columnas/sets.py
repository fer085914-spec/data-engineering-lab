"""
Pensar en un set como una colección donde
    - No importa el orden
    - No permiten duplicados
    - Muy útil para responder preguntas de pertenencia, por ejemplo: ¿Esta esto?, ¿Que falta?, ¿Que sobra?
"""

columns = ["ventas_id", "fecha", "producto_id", "fecha"]
print(columns)

print(set(columns))

#
# Ejercicio parecido a lo trabajado en el extractor
#

required_colums = [
    "venta_id",
    "fecha",
    "product_id"
]

actual_columns = [
    "venta_id",
    "product_id"
]

required_set = set(required_colums)
actual_set = set(actual_columns)

print(required_set)
print(actual_set)

print(required_set - actual_set) 
print(actual_set - required_set)

actual_columns = ["venta_id", "fecha", "product_id", "comentario"]
actual_set = set(actual_columns)

print(required_set - actual_set)
print(actual_set - required_set)

# No se encuentran columnas faltantes
missing_columns = required_set - actual_set
print(missing_columns)

# Se encuentra una columna faltante
actual_columns = ["venta_id", "fecha", "comentario"]
actual_set = set(actual_columns)

missing_columns = required_set - actual_set
print(missing_columns)

#Columnas extras
actual_columns = ["venta_id", "fecha", "product_id", "comentario"]
actual_set = set(actual_columns)

extra_columns = actual_set - required_set
print(extra_columns)
