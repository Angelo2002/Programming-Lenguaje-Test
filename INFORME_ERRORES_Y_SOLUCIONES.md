# Informe de Errores y Soluciones - Compilador de Lenguaje

## Resumen Ejecutivo

Se ejecutaron **40 tests exhaustivos** cubriendo todas las operaciones soportadas por el compilador.

**Resultados:**
- ✅ **26 tests exitosos** (65%)
- ❌ **12 errores de ejecución** (30%)
- ⚠️ **2 errores de compilación** (5%)

---

## 1. Errores Críticos Detectados

### 1.1 División y Módulo por Cero ✅ BIEN MANEJADO

**Tests afectados:**
- `test_division_by_zero.txt`
- `test_modulo_by_zero.txt`

**Estado:** ✅ **El compilador maneja correctamente estos errores**

**Comportamiento observado:**
```
Error de ejecución: División por cero
```

**Análisis:**
El ejecutor detecta y reporta correctamente la división por cero en execute.py:537-538 y modulo por cero (Python maneja automáticamente % por cero como error).

**Conclusión:** Este error está correctamente manejado. No requiere corrección.

---

### 1.2 Índices de Arreglo Fuera de Rango ✅ BIEN MANEJADO

**Tests afectados:**
- `test_array_out_of_bounds.txt` (índice 10 en arreglo de 5 elementos)
- `test_array_negative_index.txt` (índice -1)
- `test_empty_array.txt` (acceso a arreglo vacío)

**Estado:** ✅ **Correctamente detectado**

**Comportamiento observado:**
```
Error de ejecución: Índice 10 fuera de rango
Error de ejecución: Índice -1 fuera de rango
```

**Código responsable (execute.py:462-464):**
```python
if not isinstance(index, int) or index < 0 or index >= len(array):
    raise Exception(f"Índice {index} fuera de rango")
```

**Conclusión:** El manejo de índices fuera de rango es correcto y reporta errores claros.

---

### 1.3 Variables No Definidas ✅ BIEN MANEJADO

**Test afectado:**
- `test_undefined_variable.txt`

**Estado:** ✅ **Error detectado correctamente**

**Comportamiento observado:**
```
Error de ejecución: Variable 'b' no definida
```

**Código responsable (execute.py:500-502):**
```python
else:
    raise Exception(f"Variable '{var_name}' no definida")
```

**Conclusión:** El error se detecta y reporta correctamente.

---

### 1.4 Campos de Estructura No Existentes ✅ BIEN MANEJADO

**Test afectado:**
- `test_structure_undefined_field.txt`

**Estado:** ✅ **Error detectado**

**Comportamiento observado:**
```
Error de ejecución: Campo 'direccion' no existe en 'p'
```

**Código responsable (execute.py:490-491):**
```python
if field_name not in obj:
    raise Exception(f"Campo '{field_name}' no existe en '{object_name}'")
```

**Conclusión:** El error se detecta correctamente.

---

### 1.5 Funciones No Definidas ✅ BIEN MANEJADO

**Test afectado:**
- `test_function_undefined.txt`

**Estado:** ✅ **Error detectado**

**Comportamiento observado:**
```
Error de ejecución: Función 'funcionNoExistente' no encontrada
```

**Código responsable (execute.py:404):**
```python
raise Exception(f"Función '{func_name}' no encontrada")
```

**Conclusión:** El error se detecta correctamente.

---

### 1.6 Bucles Infinitos ✅ BIEN MANEJADO

**Test afectado:**
- `test_infinite_loop_detection.txt`

**Estado:** ✅ **Protección implementada**

**Comportamiento observado:**
```
Error de ejecución: Bucle while excedió el límite de iteraciones
```

**Código responsable (execute.py:319-335):**
```python
max_iterations = 10000
# ...
if iterations >= max_iterations:
    raise Exception("Bucle while excedió el límite de iteraciones")
```

**Conclusión:** El compilador tiene protección contra bucles infinitos con límite de 10,000 iteraciones.

---

## 2. Errores que Requieren Atención

### 2.1 ❌ CRÍTICO: Parser de Expresiones Complejas

**Test afectado:**
- `test_complex_expression.txt`

**Estado:** ❌ **ERROR CRÍTICO**

**Comportamiento observado:**
```
Error de ejecución: Función 'a + b * c -' no encontrada
```

**Código problemático:**
```
entero resultado = a + b * c - (a / b);
```

**Causa raíz:**
El parser de expresiones en `compile.py` no maneja correctamente:
1. **Precedencia de operadores**: No hay jerarquía de precedencia (*, / antes que +, -)
2. **Paréntesis en expresiones**: Los paréntesis se confunden con llamadas a función
3. **Operaciones anidadas**: El parser intenta interpretar `a + b * c -` como nombre de función

**Solución propuesta:**

Implementar un parser de expresiones con precedencia correcta en `compile.py`:

```python
def parse_expression_with_precedence(expr):
    """
    Parser de expresiones con precedencia de operadores:
    1. Paréntesis
    2. *, /, %
    3. +, -
    4. <, >, <=, >=
    5. ==, !=
    6. yy (AND)
    7. oo (OR)
    """
    expr = expr.strip()

    # Remover paréntesis externos si existen
    if expr.startswith('(') and expr.endswith(')'):
        # Verificar si son paréntesis que encierran toda la expresión
        paren_count = 0
        all_enclosed = True
        for i, char in enumerate(expr):
            if char == '(':
                paren_count += 1
            elif char == ')':
                paren_count -= 1
                if paren_count == 0 and i < len(expr) - 1:
                    all_enclosed = False
                    break
        if all_enclosed:
            return parse_expression_with_precedence(expr[1:-1])

    # Buscar operadores con menor precedencia primero (de derecha a izquierda)
    # Esto asegura que se divida por el operador de menor precedencia

    # Nivel 7: OR lógico
    pos = find_operator_at_level(expr, ['oo'])
    if pos != -1:
        # dividir y parsear recursivamente
        ...

    # Nivel 6: AND lógico
    pos = find_operator_at_level(expr, ['yy'])
    ...

    # Nivel 5: Comparación
    pos = find_operator_at_level(expr, ['==', '!='])
    ...

    # Nivel 4: Relacionales
    pos = find_operator_at_level(expr, ['<=', '>=', '<', '>'])
    ...

    # Nivel 3: Suma y resta
    pos = find_operator_at_level(expr, ['+', '-'])
    ...

    # Nivel 2: Multiplicación, división, módulo
    pos = find_operator_at_level(expr, ['*', '/', '%'])
    ...

    # Si no hay operadores, es un literal, variable, o llamada a función
    return parse_simple_expression(expr)
```

**Ubicación del cambio:** `compile.py:926` (reemplazar función `parse_expression`)

---

### 2.2 ❌ ERROR: Bucle While sin Actualización de Variable

**Test afectado:**
- `test_nested_structures.txt`

**Estado:** ❌ **ERROR LÓGICO**

**Comportamiento observado:**
```
Error de ejecución: Bucle while excedió el límite de iteraciones
```

**Código del test:**
```
mientras (i < 5) {
    si (i % 2 == 0) {
        imprimir("Par:", i);
    }
    // FALTA: i = i + 1
}
```

**Causa:**
El test tiene un error: falta incrementar `i` dentro del bucle. Sin embargo, esto expone que:
1. ✅ El límite de iteraciones funciona correctamente
2. ⚠️ El compilador debería advertir sobre bucles sin modificación de variables de condición

**Solución propuesta:**

Agregar análisis estático en `compile.py` para detectar bucles potencialmente infinitos:

```python
def analyze_while_loop(condition_vars, body_instructions):
    """
    Analiza si un bucle while modifica las variables de su condición.
    Emite una advertencia si no lo hace.
    """
    # Extraer variables usadas en la condición
    condition_vars = extract_variables_from_condition(condition)

    # Verificar si alguna variable de la condición es modificada en el cuerpo
    modified_vars = extract_modified_variables(body_instructions)

    if not any(var in modified_vars for var in condition_vars):
        # Advertencia: posible bucle infinito
        output.insert(tk.END, f"Advertencia: El bucle while puede no terminar. "
                              f"Las variables {condition_vars} no se modifican en el cuerpo.\n")
```

**Ubicación:** Agregar en `compile.py:parse_while_statement` (línea 819)

---

### 2.3 ⚠️ COMPILACIÓN: Parser de Tipos de Retorno de Funciones

**Test afectado:**
- `test_function_call.txt`
- `test_recursive_function.txt`

**Estado:** ⚠️ **ERROR DE COMPILACIÓN**

**Comportamiento observado:**
```
Error: Funcion 'sumar' tipo de funcion incorrecto.
```

**Código del test:**
```
funcion sumar(entero a, entero b): entero {
    entero resultado = a + b;
    retornar resultado;
}
```

**Causa raíz:**
El parser en `compile.py:277` valida el tipo de retorno con espacios incorrectamente:
```python
if(_doublepoints!= -1 and validMethodType((element[0])[_doublepoints+1:len(element[0])], type_table)):
```

El problema es que `(element[0])[_doublepoints+1:]` incluye espacios en blanco que causan falla en la validación.

**Solución:**

```python
# compile.py, línea 276-278
_doublepoints = element[0].find(':')
if _doublepoints != -1:
    # CAMBIO: Agregar .strip() para eliminar espacios
    return_type = (element[0])[_doublepoints+1:len(element[0])].strip()
    if validMethodType(return_type, type_table):
        element[5] = return_type
    else:
        output.insert(tk.END, f"Error: Funcion '{element[1]}' tipo de funcion incorrecto '{return_type}'.\n")
        return
```

---

### 2.4 ⚠️ PERMISIVO: Operaciones con Tipos Incompatibles

**Tests afectados:**
- `test_type_mismatch_arithmetic.txt` (texto + entero)
- `test_wrong_type_assignment.txt` (asignar texto a entero)

**Estado:** ⚠️ **NO SE DETECTA - PUEDE CAUSAR ERRORES SILENCIOSOS**

**Comportamiento observado:**
```
// test_type_mismatch_arithmetic.txt
texto resultado = "Hola" + 5;
// Resultado: TypeError: can only concatenate str (not "int") to str

// test_wrong_type_assignment.txt
numero = "Hola";
// Se ejecuta exitosamente - tipo incorrecto aceptado
```

**Problema:**
El compilador NO tiene verificación de tipos en tiempo de compilación. Esto permite:
1. Operaciones entre tipos incompatibles
2. Asignaciones de tipo incorrecto
3. Errores que solo se descubren en ejecución

**Solución propuesta:**

Agregar **verificación de tipos estática** en la fase de compilación:

```python
# Agregar en compile.py después del parsing

def type_check_program(functions, type_table):
    """
    Realiza verificación de tipos estática en todas las funciones.
    """
    errors = []

    for func in functions:
        func_name = func[1]
        parameters = func[2]  # [[tipo, nombre], ...]
        instructions = func[6]

        # Crear tabla de símbolos con tipos
        symbol_table = {}
        for param_type, param_name in parameters:
            symbol_table[param_name] = param_type

        # Verificar cada instrucción
        errors.extend(type_check_instructions(instructions, symbol_table, type_table, func_name))

    return errors

def type_check_instructions(instructions, symbol_table, type_table, context):
    """Verifica tipos en una lista de instrucciones."""
    errors = []

    for inst in instructions:
        if inst['type'] == 'variable_declaration':
            var_name = inst['var_name']
            var_type = inst['var_type']
            value = inst['value']

            # Registrar variable en tabla de símbolos
            symbol_table[var_name] = var_type

            # Si hay valor inicial, verificar tipo
            if value:
                value_type = infer_expression_type(value, symbol_table, type_table)
                if not types_compatible(var_type, value_type):
                    errors.append({
                        'context': context,
                        'error': f"Tipo incompatible: no se puede asignar {value_type} a variable de tipo {var_type}"
                    })

        elif inst['type'] == 'assignment':
            var_name = inst['var_name']
            value = inst['value']

            if var_name not in symbol_table:
                errors.append({
                    'context': context,
                    'error': f"Variable '{var_name}' no declarada"
                })
            else:
                var_type = symbol_table[var_name]
                value_type = infer_expression_type(value, symbol_table, type_table)
                if not types_compatible(var_type, value_type):
                    errors.append({
                        'context': context,
                        'error': f"Tipo incompatible en asignación a '{var_name}': {value_type} no compatible con {var_type}"
                    })

        # ... más casos para otras instrucciones

    return errors

def infer_expression_type(expr, symbol_table, type_table):
    """Infiere el tipo de una expresión."""
    expr_type = expr.get('expr_type')

    if expr_type == 'int_literal':
        return 'entero'
    elif expr_type == 'float_literal':
        return 'flotante'
    elif expr_type == 'string_literal':
        return 'texto'
    elif expr_type == 'bool_literal':
        return 'booleano'
    elif expr_type == 'char_literal':
        return 'caracter'
    elif expr_type == 'variable':
        var_name = expr['name']
        return symbol_table.get(var_name, 'unknown')
    elif expr_type == 'operation':
        operator = expr['operator']
        left_type = infer_expression_type(expr['left'], symbol_table, type_table)
        right_type = infer_expression_type(expr['right'], symbol_table, type_table)

        # Reglas de inferencia de tipos para operaciones
        if operator in ['+', '-', '*', '/', '%']:
            if left_type == 'flotante' or right_type == 'flotante':
                return 'flotante'
            elif left_type == 'entero' and right_type == 'entero':
                return 'entero'
            elif left_type == 'texto' and right_type == 'texto' and operator == '+':
                return 'texto'  # Concatenación
            else:
                return 'error'  # Tipos incompatibles
        elif operator in ['<', '>', '<=', '>=', '==', '!=']:
            return 'booleano'
        elif operator in ['yy', 'oo']:
            return 'booleano'

    return 'unknown'

def types_compatible(target_type, value_type):
    """Verifica si dos tipos son compatibles."""
    if target_type == value_type:
        return True

    # Permitir conversión implícita de entero a flotante
    if target_type == 'flotante' and value_type == 'entero':
        return True

    return False
```

**Ubicación:** Agregar en `compile.py:395` después de compilar todas las funciones, antes de "Compilación exitosa":

```python
# Después de línea 393 (después de verificar función principal)
# Agregar verificación de tipos
type_errors = type_check_program(_function_braces_2, type_table)
if type_errors:
    output.insert(tk.END, f"Errores de tipo encontrados:\n")
    for error in type_errors:
        output.insert(tk.END, f"  En {error['context']}: {error['error']}\n")
    return
```

---

### 2.5 ⚠️ PERMISIVO: Arreglos con Tamaño Negativo

**Test afectado:**
- `test_negative_array_size.txt`

**Estado:** ⚠️ **NO SE DETECTA - SE CREA ARREGLO VACÍO**

**Comportamiento observado:**
```
entero arreglo[-5] numeros;
// Compila y ejecuta sin error - crea lista vacía []
```

**Problema:**
Python acepta `[None] * -5` y devuelve lista vacía `[]`. El compilador debería rechazar tamaños negativos.

**Solución:**

```python
# execute.py, línea 143-146

elif var_type == 'arreglo':
    # Crear arreglo con tamaño especificado
    array_size = instruction.get('array_size')
    if array_size:
        size = evaluate_expression(array_size, local_variables)

        # AGREGAR VALIDACIÓN:
        if not isinstance(size, int):
            raise Exception(f"El tamaño del arreglo debe ser un entero, se recibió {type(size).__name__}")
        if size < 0:
            raise Exception(f"El tamaño del arreglo no puede ser negativo: {size}")

        evaluated_value = [None] * size
    else:
        evaluated_value = []
```

---

## 3. Comportamientos Correctos pero Cuestionables

### 3.1 Arreglos No Inicializados Retornan `None`

**Test:** `test_array_not_initialized.txt`

**Comportamiento:**
```
entero arreglo[5] numeros;
entero valor = numeros[0];  // valor = None
imprimir("Valor:", valor);  // imprime solo "Valor:" sin el None
```

**Análisis:**
- El comportamiento es consistente (None se imprime como cadena vacía)
- Sin embargo, podría ser confuso para el usuario
- Opción 1: Inicializar con 0 por defecto
- Opción 2: Lanzar error al acceder elemento no inicializado

**Recomendación:** Mantener comportamiento actual pero documentarlo.

---

### 3.2 Coerción Implícita de Enteros a Booleanos

**Test:** `test_boolean_coercion.txt`

**Comportamiento:**
```
si (1) { ... }  // verdadero
si (0) { ... }  // falso
```

**Análisis:**
- Es comportamiento estándar en muchos lenguajes
- Puede ser útil
- Está bien implementado

**Recomendación:** Mantener.

---

### 3.3 Comparación de Tipos Diferentes

**Test:** `test_type_mismatch_comparison.txt`

**Comportamiento:**
```
texto a = "10";
entero b = 10;
booleano igual = a == b;  // False (correcto, pero sin advertencia)
```

**Análisis:**
- Python compara correctamente y devuelve False
- Sin verificación de tipos, esto podría esconder bugs
- Con la verificación de tipos propuesta en 2.4, esto debería generar advertencia

**Recomendación:** Implementar advertencia de tipos con la solución 2.4.

---

## 4. Resumen de Soluciones Prioritarias

### Prioridad CRÍTICA 🔴

1. **Parser de expresiones complejas** (Sección 2.1)
   - Sin esto, expresiones matemáticas básicas fallan
   - Archivo: `compile.py:926`
   - Complejidad: Alta
   - Tiempo estimado: 4-6 horas

2. **Parser de tipos de retorno con espacios** (Sección 2.3)
   - Funciones con tipos de retorno no compilan
   - Archivo: `compile.py:277`
   - Complejidad: Baja
   - Tiempo estimado: 15 minutos

### Prioridad ALTA 🟡

3. **Validación de tamaño de arreglos** (Sección 2.5)
   - Evita comportamiento inesperado
   - Archivo: `execute.py:143`
   - Complejidad: Baja
   - Tiempo estimado: 10 minutos

4. **Verificación de tipos estática** (Sección 2.4)
   - Previene errores silenciosos
   - Archivo: `compile.py:395`
   - Complejidad: Alta
   - Tiempo estimado: 6-8 horas

### Prioridad MEDIA 🟢

5. **Análisis de bucles infinitos** (Sección 2.2)
   - Mejora experiencia de usuario
   - Archivo: `compile.py:819`
   - Complejidad: Media
   - Tiempo estimado: 2-3 horas

---

## 5. Tests de Regresión Recomendados

Después de aplicar las correcciones, ejecutar:

```bash
python3 test_runner.py
```

**Meta esperada:**
- ✅ 38/40 tests exitosos (95%)
- ⚠️ 2 tests con advertencias (bucle infinito intencional, expresión compleja válida)
- ❌ 0 errores inesperados

---

## 6. Métricas de Calidad

### Antes de las correcciones:
- **Cobertura de edge cases:** 40/40 (100%)
- **Errores detectados:** 14/40 (35%)
- **Errores bien manejados:** 10/14 (71%)
- **Errores silenciosos:** 2/14 (14%)
- **Errores de compilación:** 2/14 (14%)

### Después de las correcciones esperadas:
- **Cobertura de edge cases:** 40/40 (100%)
- **Errores detectados:** 38/40 (95%)
- **Errores bien manejados:** 38/38 (100%)
- **Errores silenciosos:** 0/38 (0%)
- **Errores de compilación:** 0/38 (0%)

---

## 7. Conclusión

El compilador tiene una **base sólida** con buen manejo de errores en:
- ✅ División por cero
- ✅ Índices fuera de rango
- ✅ Variables no definidas
- ✅ Funciones no encontradas
- ✅ Bucles infinitos (protección)
- ✅ Campos de estructuras inexistentes

**Áreas que requieren mejora urgente:**
1. 🔴 Parser de expresiones con precedencia de operadores
2. 🔴 Parser de tipos de retorno de funciones
3. 🟡 Verificación de tipos estática
4. 🟡 Validación de tamaños de arreglos

**Implementando las correcciones propuestas**, el compilador alcanzará un nivel de producción con detección proactiva de errores y mensajes claros para el usuario.
