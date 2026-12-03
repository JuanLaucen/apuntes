def buscar_mascota(mascotas,Nombre_mascota):
    for i in range(len(mascotas)):
        if mascotas[i][nombre_buscar] == Nombre_Mascota:
            return i
        return -1
def actualizar_estado(mascotas: list) -> None:
    for mascota in mascotas:
        if mascota["peso"] <= 15.0:
            mascota["adoptado"] = True
        else:
            mascota["adoptado"] = False    
mascotas = []
salir=0
indice=0

print("==========MENU PRINCIPAL==========")
print("1. Agregar Mascota")
print("2. Busacar Mascota")
print("3. Eliminar Mascota")
print("4. Actualizar Mascota")
print("5. Mostrar Mascota")
print("6. Salir")
print("===================================")

while(salir==0):
    opcion=int(input("ingrese opcion \n"))

    match opcion:
        case 1:
            Nombre_Mascota=input("ingrese nombre de la mascota \n")
            try:
                Edad=int(input("ingrese Edad de la Mascota \n"))
                Peso=float(input("Ingrese Peso de la Mascota \n"))
                if not Nombre_Mascota.strip():
                    print("nombre de mascota invalido")
                elif 0>Edad:
                    print("Edad Invalido")
                elif 0>Peso:
                    print("Peso Invalido")
                else:
                    mascotas.append({
                        "nombre": Nombre_Mascota,
                        "Edad"  : Edad,
                        "Peso"  : Peso,
                    })
            except:
                print("no valido")    
        case 2:
            nombre_buscar=input("Ingresar nombre de la mascota para Buscar")
            posicion=buscar_mascota(mascotas,nombre_buscar)
            if posicion != 1:
                mascota_encontrada=mascotas(posicion)
                print(f"su Mascota registrada se encuentra en la: {posicion}")
                print(f"Nombre mascota {mascota_encontrada["nombre"]}")
                print(f"La edad de su mascota es  {mascota_encontrada["Edad"]}")
                print(f"El peso de su mascota registrado es: {mascota_encontrada["Peso"]}")
            else:
                print("No se encuentra la mascota solicitada")
        case 3:
            eliminar_mascota=input("ingrese nombre de mascota a eliminar")
            posicion=buscar_mascota(mascotas,eliminar_mascota)
            if posicion != -1 :
                mascota_borrada = mascotas.pop(posicion)
                print(f"la mascota {eliminar_mascota["nombre"]} a sido borrada de la lista con exito")
            else:
                print("mascota para eliminar no encontrada")
        case 4:
            actualizar_estado(mascotas)
            print("Estados de adopción actualizados según el peso.")   
        case 5:
            print()
        case 6:
            salir+=1
            print("Gracias por usar el sistema. vuelva pronto")