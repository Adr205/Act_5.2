#!/usr/bin/env python3
"""
Compute Sales - Calcula el total de ventas a partir de catálogo y registro de ventas.
"""

import json
import sys
import time
import os


def cargar_precios(archivo):
    """
    Carga el catálogo de precios desde un archivo JSON.
    Retorna un diccionario que mapea el título del producto al precio.
    """
    precios = {}
    try:
        with open(archivo, encoding='utf-8') as f:
            datos = json.load(f)
    except (OSError, json.JSONDecodeError) as e:
        print(f"Error al leer {archivo}: {e}", file=sys.stderr)
        return precios

    # Caso 1: lista de productos
    if isinstance(datos, list):
        for prod in datos:
            nombre = prod.get('title') or prod.get('name') or prod.get('product')
            precio = prod.get('price')
            if nombre and precio is not None:
                try:
                    precios[nombre.strip()] = float(precio)
                except (ValueError, TypeError):
                    print(f"Precio inválido ignorado: {prod}", file=sys.stderr)

    # Caso 2: diccionario directo {producto: precio}
    elif isinstance(datos, dict):
        for nombre, precio in datos.items():
            try:
                precios[nombre.strip()] = float(precio)
            except (ValueError, TypeError):
                pass

    return precios


def cargar_ventas(archivo):
    """
    Carga los registros de ventas desde un archivo JSON.
    Retorna una lista de ventas, cada una con su ID y lista de productos.
    """
    ventas = []
    try:
        with open(archivo, encoding='utf-8') as f:
            datos = json.load(f)
    except (OSError, json.JSONDecodeError) as e:
        print(f"Error al leer {archivo}: {e}", file=sys.stderr)
        return ventas

    # Si viene envuelto en {"sales": [...]}
    if isinstance(datos, dict) and 'sales' in datos:
        datos = datos['sales']

    if not isinstance(datos, list):
        print("Formato de ventas no reconocido", file=sys.stderr)
        return ventas

    for venta in datos:
        if not isinstance(venta, dict):
            continue

        # Dos formatos comunes
        productos = venta.get('products') or venta.get('items')
        if productos and isinstance(productos, list):
            id_venta = venta.get('id') or venta.get('sale_id') or '?'
            ventas.append({'id': id_venta, 'items': productos})
            continue

        # Si cada fila es un producto
        producto = venta.get('Product') or venta.get('product')
        cantidad = venta.get('Quantity') or venta.get('quantity') or 1
        id_venta = venta.get('SALE_ID') or venta.get('sale_id') or venta.get('id')

        if producto:
            # Si ya existe una venta
            encontrado = False
            for v in ventas:
                if v['id'] == id_venta:
                    v['items'].append({'product': producto, 'quantity': cantidad})
                    encontrado = True
                    break
            if not encontrado:
                ventas.append({
                    'id': id_venta or len(ventas)+1,
                    'items': [{'product': producto, 'quantity': cantidad}]
                })

    return ventas


def buscar_precio(precios, nombre):
    """
    Busca el precio de un producto en el catálogo de precios.
    Retorna el precio si se encuentra, None si no se encuentra.
    """
    nombre = str(nombre).strip()
    if nombre in precios:
        return precios[nombre]
    nombre_low = nombre.lower()
    for k, v in precios.items():
        if k.lower() == nombre_low:
            return v
    return None


def procesar_venta(venta, precios):
    """Procesa una venta y retorna (subtotal, lista de líneas de detalle)."""
    subtotal = 0.0
    detalle = [f"Venta {venta['id']}:"]
    for item in venta['items']:
        prod = item.get('product') or item.get('Product') or item.get('name')
        cant = item.get('quantity') or item.get('Quantity') or 1
        if not prod:
            continue
        precio = buscar_precio(precios, prod)
        if precio is None:
            print(f"Producto no encontrado: {prod!r} (venta {venta['id']})",
                  file=sys.stderr)
            continue
        try:
            parcial = precio * float(cant)
        except (ValueError, TypeError):
            print(f"Error en cantidad/precio: {item}", file=sys.stderr)
            continue
        subtotal += parcial
        detalle.append(
            f"  {prod:<30} {cant:>3} x ${precio:6.2f} = ${parcial:8.2f}"
        )
    detalle.append(f"  Subtotal: ${subtotal:.2f}\n")
    return subtotal, detalle


def generar_reporte(registros, precios, inicio):
    """Genera el reporte completo. Retorna (total_general, lista de líneas)."""
    lineas = ["=" * 50, "     REPORTE DE VENTAS     ", "=" * 50, ""]
    total_general = 0.0
    for venta in registros:
        subtotal, detalle = procesar_venta(venta, precios)
        lineas.extend(detalle)
        total_general += subtotal
    lineas.append("=" * 50)
    lineas.append(f"TOTAL GENERAL: ${total_general:.2f}")
    lineas.append(f"Tiempo transcurrido: {time.time() - inicio:.3f} segundos")
    lineas.append("=" * 50)
    return total_general, lineas


def guardar_reporte(lineas, archivo_salida):
    """Escribe el reporte en output/archivo_salida."""
    carpeta = "output"
    os.makedirs(carpeta, exist_ok=True)
    ruta = os.path.join(carpeta, archivo_salida)
    try:
        with open(ruta, 'w', encoding='utf-8') as f:
            f.write("\n".join(lineas))
        print(f"\nGuardado en: {ruta}")
    except (OSError, PermissionError) as e:
        print(f"No se pudo guardar el archivo: {e}", file=sys.stderr)


def main():
    """Punto de entrada principal."""
    if len(sys.argv) < 3:
        print("Uso: python compute_sales.py precios.json ventas.json [resultado.txt]")
        return 1

    archivo_precios = sys.argv[1]
    archivo_ventas = sys.argv[2]
    archivo_salida = sys.argv[3] if len(sys.argv) > 3 else "sales_results.txt"
    inicio = time.time()

    precios = cargar_precios(archivo_precios)
    if not precios:
        print("No se pudieron cargar precios. Terminando.")
        return 1

    registros = cargar_ventas(archivo_ventas)
    if not registros:
        print("No se cargaron ventas.")

    _, lineas = generar_reporte(registros, precios, inicio)
    print("\n".join(lineas))
    guardar_reporte(lineas, archivo_salida)
    return 0


if __name__ == '__main__':
    sys.exit(main())
