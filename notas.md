# Comandos importantes 
 
1. Hacer un .tar de una imagen que ya esta en la computadora:

```bash
    docker save -o <nombre_del_archivo>.tar <nombre_de_la_imagen>
```

2. Cargar la imagen desde un archivo .tar:
```bash
    docker load -i <nombre_del_archivo>.tar
```

##
- Listas -> []
- Tupla -> ()
- Diccionario -> {clave:valor}
- SET -> {"id_alumno"}

Tomar dos listas de columnas
    - Convertir a un set
    - Comprobar A-B y B-A

Un set es una colección donde:
1. No importa el orden
2. No se permiten duplicados
3. Son utiles para responder preguntas de pertenencias: ¿Esta esto?, ¿Que falta?, ¿Que sobra?