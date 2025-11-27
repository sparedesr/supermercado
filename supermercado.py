def productoMasCaro(productos):
  masCaro = ""
  precioMasAlto = 0
  for linea in productos:
    registro = linea.strip().split(',')
    #print(registro)
    nombre = registro[1]
    precio = float(registro[2])
    if precio > precioMasAlto:
      precioMasAlto = precio
      masCaro = nombre
      #print(precioMasAlto)
      #print(masCaro)
  return masCaro

def valorTotalBodega(productos):
  total = 0
  for linea in productos:
    registro = linea.strip().split(',')
    #print(registro)
    id, nombre, precio, cantidad = registro
    total += float(precio) * int(cantidad)
    #print(total)
  return total

def productoConMasIngresos(items, productos):
  # Creamos un diccionario con los datos del archivo productos
  # para que sean más fáciles de acceder
  dProd = {}
  for linea in productos:
    id, nombre, precio, cantidad = linea.strip().split(',')
    dProd[id] = (nombre, float(precio))
  #print(dProd)

  ventasPorProducto = {}
  for linea in items:
    registro = linea.strip().split(';')
    id = registro[1]
    cantidad = int(registro[2])
    #print("id:",id,"cantidad", cantidad)
    if id in ventasPorProducto:
      ventasPorProducto[id] += dProd[id][1] * cantidad
      #print(idProducto, precio*cantidad)
    else :
      ventasPorProducto[id] = dProd[id][1] * cantidad
      #print(ventasPorProducto)
  idMasVentas = max(ventasPorProducto, key=ventasPorProducto.get)
  #print(idMasVentas)
  return dProd[idMasVentas][0]

def totalVentasDelMes(año, mes, items, productos, ventas):
  ventasMes=[]
  for linea in ventas:
    numBoleta, fechaStr, rut = linea.strip().split(';')
    #print(numBoleta, fechaStr, rut)
    diaBoleta, mesBoleta, añoBoleta = fechaStr.split('-')
    #print(diaBoleta, mesBoleta, añoBoleta)
    if int(añoBoleta) == año and int(mesBoleta) == mes:
      ventasMes.append(numBoleta)
  #print(ventasMes)

  dProd = {}
  for linea in productos:
    id, nombre, precio, cantidad = linea.strip().split(',')
    dProd[id] = (nombre, float(precio))

  total = 0
  for linea in items:
    numBoleta, idProducto, cantidad = linea.strip().split(';')
    if numBoleta in ventasMes:
      total += dProd[idProducto][1] * int(cantidad)
  #print(total)
  return total



mesConsultado = 10
añoConsultado = 2010

with open('productos.csv', 'r') as productos:
  p = productos.readlines()
with open('items.csv', 'r') as items:
  i = items.readlines()
with open('ventas.csv', 'r') as ventas:
  v = ventas.readlines()
with open('informe.txt', 'w', encoding='utf-8') as informe:
  informe.write(f"El producto más caro es {productoMasCaro(p)}\n")
  informe.write(f"El valor total de la bodega es de ${valorTotalBodega(p)}\n")
  informe.write(f"El producto con más ingresos es {productoConMasIngresos(i, p)}\n")
  informe.write(f"En el período de {mesConsultado}/{añoConsultado}, el total de ventas es de ${totalVentasDelMes(añoConsultado, mesConsultado, i, p, v)}\n")

