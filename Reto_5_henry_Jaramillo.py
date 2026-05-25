# Matriz del menú
menu = [
    ["Hamburguesa", "comida" ,15000],
    ["Pizza", "comida" ,20000],
    ["Jugo Natural", "bebidas" ,8000],
    ["Gaseosa", "bebidas" ,12000],
    ["Helado", "postre" ,7000],
    ["Torta", "postre" ,11000]
]
#Definimos las condificiones del problema.

categoria_objetivo = "bebidas"
umbral = 10000

#Creamos la funciones para resolver el problema.

def calcular_precio_final(categoria, precio, categoria_objetivo, umbral):
    if categoria == categoria_objetivo and precio > umbral:
        descuento = precio * 0.15
        precio_final = precio - descuento
    else:
        precio_final = precio
        
    return precio_final


#vamos a recorrer la matriz

for producto in menu:
    nombre = producto[0]
    categoria = producto[1]
    precio = producto[2]
    
    #llamamos a la función para calcular el precio final
    precio_final = calcular_precio_final(categoria, precio, categoria_objetivo, umbral)
    
    #mostramos el resultado
    print("Producto:", nombre)
    print("Categoria:", categoria)
    print("Precio base:", precio)
    print("Precio final:", precio_final)
    print("-----------------------------")