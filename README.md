# Compute Sales - Documentación del Proyecto

## Descripción
Programa en Python que calcula el costo total de ventas a partir de un catálogo de precios y registros de ventas en formato JSON. Estructura organizada según estándares PEP-8.

## Estructura del Proyecto (PEP-8)

```
A01242469_A5_2/
├── compute_sales.py           # Programa principal (Req4: nombre obligatorio)
├── README.md
├── data/                     # Archivos de entrada (snake_case)
│   ├── price_catalogue.json
│   ├── sales_record.json
│   ├── price_catalogue_large.json
│   ├── sales_record_large.json
│   └── sales_record_con_errores.json
├── output/                   # Resultados generados
│   └── sales_results.txt
```

**Convenciones PEP-8 aplicadas:**
- Carpetas en minúsculas: `data`, `output`
- Archivos con snake_case: `product_list.json`, `tc1_sales.json.json`,`tc2_sales.json.json`,`tc3_sales.json.json`

## Requisitos Cumplidos

| Req | Descripción | Estado |
|-----|-------------|--------|
| Req1 | Invocación por línea de comandos con 2 archivos JSON | ✓ |
| Req2 | Cálculo del costo total, salida en pantalla y SalesResults.txt | ✓ |
| Req3 | Manejo de datos inválidos, errores en consola, ejecución continúa | ✓ |
| Req4 | Nombre del programa: compute_sales.py | ✓ |
| Req5 | Formato: python compute_sales.py priceCatalogue.json salesRecord.json | ✓ |
| Req6 | Soporta archivos con cientos a miles de ítems | ✓ |
| Req7 | Tiempo de ejecución al final (pantalla y archivo) | ✓ |
| Req8 | Cumplimiento PEP-8 | ✓ |

## Uso

```bash
# Formato básico (archivos en data/)
python3 compute_sales.py data/product_list.json data/tc1_sales.json
```

Los resultados se guardan por defecto en `output/SalesResults.txt`.

## Resultados de Verificación

### Flake8
```bash
python3 -m flake8 compute_sales.py --max-line-length=88
```
**Resultado:** Sin errores (E***, W***, F***, C9**)

### Pylint
```bash
python3 -m pylint compute_sales.py
```
**Resultado:** 10.00/10

### Pruebas de Ejecución

#### Prueba 1 (tc1)
```bash
python3 compute_sales.py data/product_list.json data/tc1_sales.json
```
- **Salida:** Total $2,481.86
- **Tiempo:** 0.001 segundos

#### Prueba 2 (tc2)
```bash
python3 compute_sales.py data/product_list.json data/tc2_sales.json
```
- **Salida:** Total $166,568.23
- **Tiempo:** 0.001 segundos

#### Prueba 3: Datos con productos no encontrados (tc2)
```bash
python3 compute_sales.py data/product_list.json data/tc3_sales.json
```
- **Advertencias en consola:** Productos no presentes en catálogo (ej. 'Elotes', 'Frijoles')
- **Total calculado:** $165,235.37
- **Tiempo:** 0.001 segundos