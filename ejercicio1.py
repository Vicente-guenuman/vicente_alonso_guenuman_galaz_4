mascotas = []

def validar_apodo(apodo):
    
    return apodo.strip != "" and apodo.replace(" ","").isalpha()

def validar_meses(meses):
    
    return meses >=2

def validar_temperatura(temperatura):
    
    return temperatura >30.0

def mostrar_menu():
    print("==== MENU PRINCIPAL ====")
    print("1. Registrar mascota")
    print("2. Consultar mascota")
    print("3. Dar de baja mascota")
    print("4. Actualizar estado")
    print("5. Listar mascota")
    print("6. Salir")
    
def leer_opcion():
    
    opcion = 0
    
    while (opcion <1 or opcion >6):
        try:
            opcion=int(input("Ingrese una de las opciones del menu: "))
            if opcion <1 or opcion >6:
                print("Opcion invalida.")
        except:
            print("Error, debe ingresar un numero entero.")
            opcion = 0
    return opcion
    
def consultar_mascota(lista):
    apodo = input("Ingrese el apodo de la mascota: ")
    if not validar_apodo(apodo):
        print("Error, el espacio no puede quedar vacio o contener numeros.")
        return
    
    meses = 0
    
    while (meses <=0):
        try:
            meses = int(input("Ingrese la meses de la mascota: "))
            if not validar_meses(meses):
                print("Error, debe ingresar una meses mayor 0 igual a 2.")
        except:
            print("Error, debe ingresar un numero entero.")
            meses = 0
    
    temperatura = 0
    
    while (temperatura <=0):
        try:
            temperatura = float(input("Ingrese el temperatura de la mascota: "))
            if not validar_temperatura(temperatura):
                print("Error, ingrese un temperatura mayor a 0.")
        except:
            print("Error, debe ingresar un numero decimal.")
            temperatura = 0
        
        mascota = {
            "apodo": apodo,
            "meses": meses,
            "temperatura": temperatura,
            "vacunado": False
        }
        lista.append(mascota)
        
        print("Mascota registrada exitosamente.")
        
def listar_mascota(lista, apodo):
    
    for posicion in range (len(lista)):
        if lista[posicion]["apodo"] == apodo:
            return posicion
    return -1

def eliminar_mascota(lista):
    
    apodo = input("Ingrese el apodo de la mascota que desea eliminar: ")
    posicion = listar_mascota(lista, apodo)
    if posicion == -1:
        print(f"La mascota con apodo", {apodo}, "no se encuentra registrada.")
    else:
        lista.pop(posicion)
        print("Mascota dada de baja exitosamente.")

def actualizar_estado(lista):
    
    for mascota in lista:
        
        if mascota ["temperatura"] > 30.0:
            mascota ["vacunada"] = True
        else:
            mascota ["pendiente vacuna"] = False
            
    print("Estados actualizados exitosamente")
        
def listar_mascotas(lista):
    if len(lista) ==0:
        print("No hay mascotas registradas.")
        return
    
    actualizar_estado(lista)
    
    print("=== LISTA DE MASCOTAS ===")
    
    for mascota in lista:
        
        if mascota["vacunado"]:
        
            estado = "VACUNADO"
        else:
            estado = "PENDIENTE VACUNA"
    
        print(f"apodo: {mascota['apodo']} ")
        print(f"meses: {mascota ['meses']}")
        print(f"temperatura: {mascota ['temperatura']}")
        print(f"Estado: {estado}")
        print("-"*30)
    
    
    
    
mascotas = []

opcion = 0 

while opcion !=6:
    mostrar_menu()
    
    opcion = leer_opcion()
    
    match opcion:
        
        case 1:
            
            consultar_mascota(mascotas)
            
        case 2:
            
            apodo = input("Ingrese un apodo para buscar: ")
            posicion = listar_mascotas(mascotas, apodo)
            if posicion == -1:
                print("Mascota no encontrada.")
            else:
                mascota = mascotas[posicion]
                
                print("=== MASCOTA ENCONTRADA ===")
                print(f"apodo: {mascota['apodo']}")
                print(f"meses: {mascota['meses']}")
                print(f"temperatura: {mascota['temperatura']}")
                if mascota["vacunado"]:
                    print("Estado: VACUNADO")
                else:
                    print("Estado: PENDIENTE VACUNA")
                
        case 3:
            eliminar_mascota(mascotas)
        case 4:
            actualizar_estado(mascotas)
        case 5:
            listar_mascotas(mascotas)
        case 6:
            print("Gracias por usar el sistema. Vuelva pronto.")