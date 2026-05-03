print("hola")
print("hola soy tu chatbot")
nombre = input("como te llamas?")
print("mucho gusto", nombre)
while True:
    mensaje = input(nombre + ": ").lower()
    if "hola" in mensaje:
        print("bot: hola", nombre,)
    elif "como estas?" in mensaje:
        print("bot: Estoy bien ¿y tu?")
    elif "tu nombre" in mensaje:
        print("Bot: soy tu bot personal")
    elif "adios" in mensaje:
        print("bot: adios", nombre)
        break
    else:
        print("bot: no entiendo eso")