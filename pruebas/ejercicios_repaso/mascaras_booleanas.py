import pandas as pd

datos = {
    "Nombre": ["Ana", "Luis", "Pedro", "Arcadia", "Maximina"],
    "Edad": [22, 35, 28, 19, 40],
    "Ciudad": ["Puebla", "CDMX", "Toluca", "Puebla", "CDMX"],
    "Salario": [12000.0, 18000.0, 15000.0, 22000.0, 30000.0]
}

print(datos)

# Convertir este diccionario a un DataFrame
df = pd.DataFrame(datos)
print(df)

# Guardar en una variable la mascara booleana de todos aquellos registros donde la edad sea > a 25
Mascara_edad = df["Edad"] > 25

# Utilizando esa mascara booleana se muestren los registros con todas sus columnas que cumplen esa condición
print(Mascara_edad)
print(df.loc[Mascara_edad])
print(df.loc[df["Edad"]>25])
print(df.loc[Mascara_edad, ["Nombre", "Edad"]])
print(df.loc[df["Edad"] > 25, ["Nombre", "Salario"]])

print("======================= Query =======================")
print(df.query("Edad > 25"))

print("======================= Where =======================")
print(df.where(df["Edad"]>25))
print(df.where(df["Edad"]>25, other=0))

# Supongamos que se necesitan los empleados con edad mayor a 25 años y salario superior a 16000, utiliza dos variables, una para almacenar 
# la mascara booleana de los empleados mayores a 25 y otra variable para almacenar los salarios superiores a 16000, posteriormente combinarlas
# para mostrar todos los registros que cumplen esas dos condiciones.
Mascara_salario = df["Salario"] > 16000.0
Resultado = Mascara_edad & Mascara_salario

# Propuesta de nombres de variables:
    # Mascara_edad
    # Mascara_salario
    #Resultado

# Finalmente imprimir todo
print(Resultado)

print(df.loc[df["Edad"]> 25,  ["Nombre", "Ciudad"]])

mascara = df["Edad"] > 25

print(df.loc[mascara, ["Edad", "Salario"]])