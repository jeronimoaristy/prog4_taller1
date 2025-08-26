#Taller corte 1
nombre_producto1 = input("Ingrese el nombre del producto 1: ")
precio_producto1 = float(input("Ingrese el precio del producto 1: "))


#decisiones
if (precio_producto1 < 0):
    print("ERROR: El precio del producto no puede ser menor o igual a 0")
else:
    cantidad_producto1 = input("Ingrese el cantidad del producto 1: ")
    cantidad_producto1 = int(cantidad_producto1)
    porcentaje_descuento = float(input("ingrese el valor del descuento del producto 1:"))
    if(porcentaje_descuento <0):
     print("Errror el decuento no puede ser menor a 0")
    else:
     descuento = ((precio_producto1 * cantidad_producto1) * porcentaje_descuento)/100
     print(f"el descuento de su primer producto es de: {descuento}")
    
    if(cantidad_producto1 < 0):
        print("ERROR: La cantidad del producto no puede ser menor o igual a 0")
        
    else:
        #operadores (en este caso multiplicacion)cafe
      

        #Variables
        nombre_producto2 = input("Ingrese el nombre del producto 2: ")
        precio_producto2 = float(input("Ingrese el precio del producto 2: "))
        
        if (precio_producto2 < 0):
            print("ERROR: El precio del producto no puede ser menor o igual a 0")
        else:
            cantidad_producto2 = input("Ingrese el cantidad del producto 2: ")
            cantidad_producto2 = int(cantidad_producto2)
            porcentaje_descuento2 = float(input("ingrese el valor del descuento del producto 2:"))
            if(porcentaje_descuento2 <0):
                     print("Errror el decuento no puede ser menor a 0")
            else:
                descuento2 = ((precio_producto2*cantidad_producto2) * porcentaje_descuento2)/100
                
            if(cantidad_producto2 < 0):
                print("ERROR: La cantidad del producto no puede ser menor o igual a 0")
            
            else:
                print(f"el descuento de su segundo  producto es de: {descuento2}")
                total_producto1 = precio_producto1 * cantidad_producto1 - descuento
                total_producto2 = precio_producto2 * cantidad_producto2 - descuento2
                ahorro  = descuento + descuento2
                total_compra = total_producto1 + total_producto2 + descuento + descuento2

              
                print(f"El total de la compra es: {total_compra}, y se ahorro un total de: {ahorro}")
 
cliente_vip=int(input("si es cliente VIP inggrese el valor de 1 : "))
if(cliente_vip != 1):
    print("No se puede pagar a cuotas")
else:
    num_de_cuotas= int(input("ingrese el numero de cuotas : "))
    cuotas= total_compra/num_de_cuotas
    print(f"el valor de las cuotas queda en : {cuotas}")

num_rifa= int(input("ingrese un numero entre el 1 y el 100 : "))
if(num_rifa==17):
    valorTotal= total_compra *(90/100)
    print(f"felicistaciones tienes un super descuento de {valorTotal}")
else:
   print("suerte para la proxima")


