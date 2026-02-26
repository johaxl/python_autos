propietario = []
modelo = []
km = []
km_final = []
while True:
    print("Desea agregar un nuevo propeteario:")
    while True:
        try:
            x=int(input("\n\t0=No\n\t1=Si\n\t2=Salir\n\t: "))
            while(x<0 or x>2):
                x=int(input("Ingrese correctamente:  "))
        except:
            print("Ingrese correctamente")
        else:
            break
    if(x==1):
        while True:
            try:
                n=int(input("Ingrese cuantos usuarios desea agregar:   "))
                while(n < 0 or n >10):
                    n= int(input("\n\tERROR\n\tIngrese nuevamente\n\t>   "))
            except:
                print("\n\tIngreso alguna letra")
            else:
                break

        for i in range(n):
            pro = input(f"Ingrese propietario  {i+1} : ")
            while(pro.isalpha()==False):
                pro = input(f"Ingrese propietario correctamente  {i+1} : ")
            propietario.append(pro)
            mod = input("Ingrese modelo : ")
            while(mod.isalpha()==False):
                mod = input("Ingrese modelo correctamente: ")    
            modelo.append(mod)
            while True:
                try:
                    inicial = int(input("Ingrese km : "))
                    while(inicial < 0 or inicial >99999):
                        inicial=int(input("Ingrese datos correctos"))
                except:
                    print("Ingreso incorrecto")
                else:
                    break
            while True:
                try:
                    final = int(input("Ingrese km final : "))
                    while(final < 99 or final >99999):
                        final = int(input("Ingrese datos correctos: "))
                except:
                    print("Ingreso incorrecto")
                else:
                    break
            resultado = inicial+final
            km.append(inicial)
            km_final.append(resultado)    
    elif(x == 0):
        print("\tPropietario|\tModelo|\tKm inicial|\tKm final")	
        for elemento in zip(propietario,modelo,km,km_final):
            print("{:<20}{:<20}{:<20}{:<20}".format(elemento[0],elemento[1],elemento[2],elemento[3]))
    elif(x==2):
        print("Gracias")
        break       