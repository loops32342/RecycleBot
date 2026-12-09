import random
def Tip():
    Tips=["Apaga la luz o tus dispositivos electronicos cuando no los uses",
          "Si hay un cargador conectado a la corriente sin que este cargando nada,desconectalo",
          "El corazon de una manzana es reciclable,botalo en la caneca verde",
          "El papel,carton y plastico sirven para hacer manualidades"]
    c=random.choice(Tips)
    return c
