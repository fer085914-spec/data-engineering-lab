'''
    Dejamos el print y comenzamos con logging 

    import loggin

    logging.basicConfig(level = logging.INFO, format = "%(levelname)s - %(mesagge)s")

    logging.info("Programa inciado")
    logging.warning("Esto es una advertencia")
    logging.error("Ocurrió un error")

    DEBUG - 
    INFO - 
    WARNING - 
    ERROR - 
    CRITICAL -
'''

import logging

logging.basicConfig(
    level = logging.DEBUG,
    format = "%(levelname)s - %(mesagge)s"
)

logging.info("Programa inciado")
logging.warning("Esto es una advertencia")
logging.error("Ocurrió un error")