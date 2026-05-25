productos = [
    ["Consola", "Videojuegos", 500000],
    ["Celular", "Tecnologia", 500000],
    ["Lavadora", "Electrodomesticos", 1000000],
    ["Tablet", "Tecnologia", 200000],
    ["Blusa", "Ropa", 130000],
    ["Tenis", "Deportes", 400000]
]

def precio_final (categoria, precio):
    if categoria == "Tecnologia" and precio > 300000: 
        precio_final = precio - (precio * 0.15) 
    else: 
        precio_final = precio 
        
    return precio_final

print ()
 
for producto in productos:
    nombre = producto[0]
    categoria = producto[1]
    precio = producto[2]
    
    precio_descuento = precio_final(categoria, precio)
    
    print(f"Producto: {nombre}, Categoria: {categoria}, Precio Original: {precio}, Precio Final: {precio_descuento}")