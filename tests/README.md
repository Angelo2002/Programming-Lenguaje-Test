# Suite de Tests del Compilador

Esta carpeta contiene una suite exhaustiva de tests para el compilador del lenguaje.

## Contenido

- **40 archivos de test** (`test_*.txt`): Casos de prueba cubriendo todas las operaciones soportadas
- **test_runner.py**: Script automatizado para ejecutar todos los tests
- **test_results.json**: Resultados detallados de la última ejecución
- **ERROR_REPORT.md**: Reporte automático de errores encontrados

## Ejecución de Tests

### Ejecutar todos los tests:

```bash
python3 test_runner.py
```

### Resultados

Los resultados se guardan en:
- `test_results.json`: JSON con detalles de cada test
- `ERROR_REPORT.md`: Reporte markdown con errores organizados por categoría

### Salida esperada:

```
Ejecutando 40 tests...
================================================================================

Ejecutando: test_arithmetic_operations.txt
  Estado: ✓

...

=== RESUMEN DE RESULTADOS ===

Total de tests: 40
  success: 26
  runtime_error: 12
  compilation_error: 2
```

## Categorías de Tests

### Operaciones Aritméticas
- `test_arithmetic_operations.txt`: Suma, resta, multiplicación, división, módulo
- `test_division_by_zero.txt`: División por cero
- `test_modulo_by_zero.txt`: Módulo por cero
- `test_mixed_types_arithmetic.txt`: Operaciones con entero y flotante
- `test_complex_expression.txt`: Expresiones con múltiples operadores

### Operaciones Lógicas
- `test_boolean_operations.txt`: AND, OR, NOT
- `test_comparison_operations.txt`: ==, !=, <, >, <=, >=
- `test_boolean_coercion.txt`: Uso de enteros como booleanos

### Arreglos
- `test_array_basic.txt`: Operaciones básicas con arreglos
- `test_array_literal.txt`: Inicialización con literales
- `test_array_operations.txt`: Operaciones con elementos
- `test_array_out_of_bounds.txt`: Índice fuera de rango
- `test_array_negative_index.txt`: Índice negativo
- `test_array_not_initialized.txt`: Acceso a elementos no inicializados
- `test_empty_array.txt`: Arreglo de tamaño 0
- `test_negative_array_size.txt`: Arreglo con tamaño negativo

### Estructuras
- `test_structure_basic.txt`: Declaración y acceso a campos
- `test_structure_literal.txt`: Inicialización con literal
- `test_structure_undefined_field.txt`: Acceso a campo inexistente

### Estructuras de Control
- `test_if_statement.txt`: Condicional if
- `test_if_else.txt`: If-else
- `test_if_elseif_else.txt`: If-elseif-else
- `test_switch_statement.txt`: Switch con casos
- `test_while_loop.txt`: Bucle while
- `test_for_loop.txt`: Bucle for
- `test_infinite_loop_detection.txt`: Detección de bucle infinito
- `test_nested_structures.txt`: Estructuras anidadas

### Funciones
- `test_function_call.txt`: Llamada a función
- `test_function_undefined.txt`: Función no definida
- `test_recursive_function.txt`: Recursión

### Tipos de Datos
- `test_string_operations.txt`: Concatenación de texto
- `test_character_operations.txt`: Operaciones con caracteres
- `test_float_precision.txt`: Precisión de flotantes
- `test_null_operations.txt`: Operaciones con valores por defecto

### Detección de Errores
- `test_undefined_variable.txt`: Variable no definida
- `test_type_mismatch_arithmetic.txt`: Tipos incompatibles en aritmética
- `test_type_mismatch_comparison.txt`: Comparación de tipos diferentes
- `test_wrong_type_assignment.txt`: Asignación de tipo incorrecto

### Otros
- `test_compound_assignment.txt`: Asignaciones con operaciones
- `test_list_operations.txt`: Operaciones con listas

## Interpretación de Resultados

### Estados de Tests

- **success (✓)**: El test se ejecutó correctamente
- **runtime_error (✗)**: Error detectado en ejecución (puede ser esperado)
- **compilation_error (⚠️)**: Error en la compilación
- **exception**: Excepción no controlada

### Tests que DEBEN fallar (comportamiento esperado)

Los siguientes tests están diseñados para verificar que el compilador detecta errores:

1. `test_division_by_zero.txt` → Debe reportar "División por cero"
2. `test_modulo_by_zero.txt` → Debe reportar error de módulo por cero
3. `test_array_out_of_bounds.txt` → Debe reportar "Índice fuera de rango"
4. `test_array_negative_index.txt` → Debe reportar índice negativo
5. `test_empty_array.txt` → Debe reportar error de acceso
6. `test_undefined_variable.txt` → Debe reportar "Variable no definida"
7. `test_function_undefined.txt` → Debe reportar "Función no encontrada"
8. `test_structure_undefined_field.txt` → Debe reportar "Campo no existe"
9. `test_infinite_loop_detection.txt` → Debe reportar límite de iteraciones
10. `test_type_mismatch_arithmetic.txt` → Debe detectar tipos incompatibles

**Importante:** Si estos tests pasan con "success", significa que el compilador NO está detectando los errores y hay un problema.

## Análisis de Resultados

Después de ejecutar los tests, consultar el **INFORME_ERRORES_Y_SOLUCIONES.md** en el directorio raíz del proyecto para ver:

- Errores críticos detectados
- Errores que requieren corrección
- Soluciones propuestas con código
- Prioridades de implementación

## Agregar Nuevos Tests

Para agregar un nuevo test:

1. Crear archivo `tests/test_nombre_descriptivo.txt`
2. Escribir código en el lenguaje del compilador
3. Ejecutar `python3 test_runner.py`
4. Verificar resultados en `test_results.json`

### Ejemplo de test:

```
// tests/test_mi_funcionalidad.txt
funcion principal() {
    // Código de prueba aquí
    entero x = 10;
    imprimir("Test:", x);
}
```

## Contacto

Para reportar problemas con los tests o el compilador, revisar el archivo `INFORME_ERRORES_Y_SOLUCIONES.md`.
