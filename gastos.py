# archivo: gastos.py
# objetivo: que el usuario ingrese  gastos y los guarde en un archivo txt

print("===REGISTRADOR DE GASTOS - MI PRIMER SCRIPT CON PLATA===")

gastos = []

while True:
    gasto = input("\¿Que gastaste?(o escribe salir para terminar): ")
    if gasto.lower() == "salir":
        break

    try:
        monto= float(input("Cuanto fue? $"))
        gastos.append({"concepto": gasto, "monto": monto})
        print(f"-> {gasto}: ${monto} -> Guardado!")

    except:
        print("Error: Por favor debes ingresar un numero en el monto")

#GUARDAR TODO EN UN ARCHIVO

with open( "mis_gastos.txt","a", encoding="utf-8") as archivo:
    for g in gastos:
        archivo.write(f"{g['concepto']} - ${g['monto']}\n")

#MOSTRAR RESUMEN FINAL
total = sum(g["monto"] for g in gastos)
print("\n" + "="*50)
print(f"GASTOS DEL DIA: {len(gastos)}")
print(f"TOTAL GASTADO: ${total:.2f}")
print("Todo guardado en mis_gastos.txt")
print("="*50)

    