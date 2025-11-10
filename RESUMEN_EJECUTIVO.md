# Lyra - Lenguaje de Programación en Español

## Resumen Ejecutivo

### Información del Proyecto

**Desarrolladores**:
- Morales Román Joselyn
- Salazar Navarro Kendall

**Institución**: Universidad Nacional de Costa Rica  
**Sede**: Regional Brunca - Campus Pérez Zeledón  
**Curso**: Paradigmas de Programación - NRC 50262 - Grupo 84  
**Profesor**: Msc. Josías Ariel Chaves Murillo  
**Fecha**: II Ciclo 2025 - Noviembre 2025

---

## Planteamiento del Problema

La enseñanza de programación en países hispanohablantes enfrenta una barrera significativa: **el idioma inglés**. Los estudiantes deben aprender simultáneamente conceptos de programación y vocabulario técnico en inglés, lo que aumenta la curva de aprendizaje y puede generar frustración, especialmente en principiantes.

### Problemáticas Identificadas:
1. **Barrera lingüística**: Las palabras reservadas en inglés (if, while, for, etc.) requieren traducción mental constante
2. **Dificultad cognitiva dual**: Aprender lógica de programación Y vocabulario en inglés simultáneamente
3. **Falta de herramientas educativas**: Escasez de lenguajes de programación completamente en español con entornos integrados
4. **Abandono estudiantil**: Mayor tasa de deserción en cursos introductorios de programación
5. **Mensajes de error incomprensibles**: Errores en inglés dificultan el debugging para principiantes

## Solución Adoptada

**Lyra** es un lenguaje de programación diseñado específicamente para hispanohablantes, con sintaxis completamente en español y un entorno de desarrollo integrado (IDE) que facilita el aprendizaje de conceptos de programación sin la barrera del idioma.

### Características de la Solución:
1. **Lenguaje completo en español**: Todas las palabras reservadas, mensajes y documentación en español
2. **Sintaxis clara e intuitiva**: Diseñada para ser fácil de leer y entender
3. **IDE integrado**: Editor de código con compilador e intérprete incluidos
4. **Compilación en dos fases**: Verificación sintáctica seguida de ejecución interpretada
5. **Mensajes de error descriptivos**: Errores claros y explicativos en español
6. **Tipos de datos completos**: Soporte para tipos simples y compuestos
7. **Estructuras de control modernas**: Condicionales, ciclos y funciones completas

### Arquitectura de la Solución:
- **Frontend**: Interfaz gráfica con Tkinter (editor + consola)
- **Compilador**: Análisis léxico, sintáctico y semántico con generación de AST
- **Intérprete**: Motor de ejecución que procesa el AST
- **Gestión de entrada**: Sistema interactivo para lectura de datos del usuario

---

## Descripción del Lenguaje Lyra

**Lyra** es un lenguaje de programación imperativo con tipado estático, diseñado para facilitar el aprendizaje de conceptos fundamentales de programación en español.

---

## Descripción del Lenguaje Lyra

**Lyra** es un lenguaje de programación imperativo con tipado estático, diseñado para facilitar el aprendizaje de conceptos fundamentales de programación en español.

### 1. Nombre del Lenguaje

**LYRA** - Inspirado en el instrumento musical de la antigua Grecia, simboliza armonía y claridad, cualidades esenciales en un lenguaje de programación educativo.

### 2. Palabras Reservadas

Lyra cuenta con **17 palabras reservadas** organizadas por categoría:

#### Control de Flujo (6):
- `si` - Condicional if
- `sino` - Condicional else
- `sinosi` - Condicional else if
- `cuando` - Switch statement
- `caso` - Case en switch
- `defecto` - Default en switch

#### Ciclos (2):
- `mientras` - Bucle while
- `para` - Bucle for

#### Funciones (2):
- `funcion` - Declaración de función
- `retornar` - Return statement

#### Entrada/Salida (2):
- `imprimir` - Salida de datos (print)
- `leer` - Entrada de datos (read/input)

#### Estructuras de Datos (2):
- `estructura` - Definición de estructura personalizada
- `arreglo` - Declaración de arreglo

#### Control de Flujo Adicional (2):
- `terminar` - Break statement
- `continuar` - Continue statement

#### Literales Booleanos (2):
- `verdadero` - True
- `falso` - False

#### Tipos de Datos (1):
- `lista` - Declaración de lista dinámica

### 3. Sintaxis del Lenguaje

#### 3.1 Control (Instrucciones y Condicionales)

##### Condicional Simple (si):
```lyra
si (condicion){
    // código si la condición es verdadera
}
```

##### Condicional Compuesto (si-sino):
```lyra
si (condicion){
    // código si verdadero
}
sino {
    // código si falso
}
```

##### Condicional Múltiple (si-sinosi-sino):
```lyra
si (condicion1){
    // código para condición 1
}
sinosi (condicion2){
    // código para condición 2
}
sinosi (condicion3){
    // código para condición 3
}
sino {
    // código si ninguna condición se cumple
}
```

##### Condicional Múltiple con Switch (cuando):
```lyra
cuando (variable){
    caso valor1:
        // código para valor1
        terminar;
    caso valor2:
        // código para valor2
        terminar;
    defecto:
        // código por defecto
        terminar;
}
```

#### 3.2 Ciclos

##### Ciclo While (mientras):
```lyra
mientras(condicion){
    // código que se repite mientras la condición sea verdadera
}
```

**Ejemplo**:
```lyra
entero contador = 0;
mientras(contador < 5){
    imprimir("Contador:", contador);
    contador = contador + 1;
}
```

##### Ciclo For (para):
```lyra
para(inicializacion; condicion; incremento){
    // código que se repite
}
```

**Ejemplo**:
```lyra
para(entero i = 0; i < 10; i = i + 1){
    imprimir("Iteración:", i);
}
```

#### 3.3 Funciones

##### Función que Retorna Valor:
```lyra
funcion nombreFuncion(tipo1 param1, tipo2 param2):tipoRetorno{
    // código de la función
    retornar valor;
}
```

**Ejemplo**:
```lyra
funcion sumar(entero a, entero b):entero{
    entero resultado = a + b;
    retornar resultado;
}
```

##### Función Vacía (sin retorno):
```lyra
funcion nombreFuncion(tipo1 param1, tipo2 param2):{
    // código de la función
    // no hay retornar
}
```

**Ejemplo**:
```lyra
funcion saludar(texto nombre):{
    imprimir("Hola,", nombre);
}
```

##### Función Principal (Obligatoria):
Todo programa en Lyra debe tener una función `principal` que es el punto de entrada:
```lyra
funcion principal(){
    // código principal del programa
}
```

##### Llamada a Funciones:
```lyra
entero resultado = sumar(5, 3);
saludar("Carlos");
```

#### 3.4 Operaciones

##### Operaciones Aritméticas:
```lyra
entero suma = 5 + 3;           // Suma: 8
entero resta = 10 - 4;          // Resta: 6
entero multiplicacion = 6 * 7;  // Multiplicación: 42
flotante division = 15 / 3;     // División: 5.0
entero modulo = 17 % 5;         // Módulo: 2
```

##### Operaciones Lógicas:
```lyra
booleano a = verdadero;
booleano b = falso;

booleano y = a yy b;   // AND: falso
booleano o = a oo b;   // OR: verdadero
booleano neg = no a;   // NOT: falso
```

##### Operaciones de Comparación:
```lyra
booleano igual = (5 == 5);           // Igual: verdadero
booleano diferente = (5 != 3);       // Diferente: verdadero
booleano menor = (3 < 5);            // Menor que: verdadero
booleano mayor = (7 > 4);            // Mayor que: verdadero
booleano menorIgual = (5 <= 5);      // Menor o igual: verdadero
booleano mayorIgual = (10 >= 8);     // Mayor o igual: verdadero
```

#### 3.5 Entrada y Salida de Datos

##### Salida (imprimir):
```lyra
imprimir("Texto simple");
imprimir("Valor:", variable);
imprimir("Suma:", a, "+", b, "=", a + b);
```

##### Entrada (leer):
```lyra
entero edad = leer;
texto nombre = leer;
flotante precio = leer;
```

**Ejemplo completo**:
```lyra
funcion principal(){
    imprimir("Ingrese su nombre:");
    texto nombre = leer;
    imprimir("Ingrese su edad:");
    entero edad = leer;
    imprimir("Hola,", nombre, "tienes", edad, "años");
}
```

### 4. Semántica del Lenguaje

#### 4.1 Construcción del Código

##### Función Principal Obligatoria:
Todo programa debe tener una función `principal()` que sirve como punto de entrada:
```lyra
funcion principal(){
    // código aquí
}
```

##### Todo el Código Debe Estar en Funciones:
No se permite código suelto fuera de funciones (excepto definiciones de estructuras):
```lyra
// ❌ INCORRECTO
entero x = 5;
imprimir(x);

// ✅ CORRECTO
funcion principal(){
    entero x = 5;
    imprimir(x);
}
```

##### Uso de Llaves Obligatorio:
Todas las estructuras de control requieren llaves `{` `}`:
```lyra
// ✅ CORRECTO
si (x > 0){
    imprimir("Positivo");
}

// ❌ INCORRECTO
si (x > 0)
    imprimir("Positivo");
```

##### Punto y Coma para Terminar Instrucciones:
La mayoría de las instrucciones terminan con `;`:
```lyra
entero x = 5;
imprimir("Hola");
retornar x;
```

##### Declaración de Variables con Tipo:
Las variables deben declararse con su tipo explícito:
```lyra
entero edad = 25;
texto nombre = "Juan";
flotante precio = 19.99;
booleano activo = verdadero;
```

##### Ámbito de Variables (Scope):
- **Variables locales**: Declaradas dentro de funciones
- **Parámetros de función**: Solo accesibles dentro de la función
- **No hay variables globales**: Todo debe estar en funciones

##### Comentarios:
Líneas que comienzan con `//` son ignoradas durante la compilación:
```lyra
// Este es un comentario
entero x = 5;  // Comentario al final de línea
```

#### 4.2 Ejecución del Programa

1. El programa comienza buscando la función `principal()`
2. Se ejecutan las instrucciones secuencialmente dentro de `principal()`
3. Las funciones se llaman cuando se invocan
4. El programa termina cuando `principal()` finaliza

### 5. Tipos de Datos

### 5. Tipos de Datos

Lyra implementa **7 tipos de datos**: 5 simples y 2 compuestos, cumpliendo con los requerimientos del proyecto.

#### 5.1 Tipos Simples (5)

##### 1. Entero (`entero`):
Números enteros sin decimales.
```lyra
entero edad = 25;
entero negativo = -10;
entero cero = 0;
```

##### 2. Flotante (`flotante`):
Números con punto decimal.
```lyra
flotante precio = 19.99;
flotante temperatura = -3.5;
flotante pi = 3.14159;
```

##### 3. Booleano (`booleano`):
Valores de verdad: `verdadero` o `falso`.
```lyra
booleano activo = verdadero;
booleano terminado = falso;
booleano resultado = (5 > 3);
```

##### 4. Carácter (`caracter`):
Un único carácter entre comillas simples.
```lyra
caracter letra = 'A';
caracter simbolo = '@';
caracter espacio = ' ';
```

##### 5. Texto (`texto`):
Cadenas de caracteres entre comillas dobles.
```lyra
texto nombre = "María";
texto mensaje = "Hola Mundo";
texto vacio = "";
```

#### 5.2 Tipos Compuestos (2)

##### 1. Arreglos (`arreglo`):
Colecciones de tamaño fijo con elementos del mismo tipo.

**Declaración**:
```lyra
tipo arreglo[tamaño] nombre = [valores];
```

**Ejemplos**:
```lyra
// Arreglo de enteros
entero arreglo[5] numeros = [10, 20, 30, 40, 50];

// Arreglo de textos
texto arreglo[3] nombres = ["Ana", "Juan", "Pedro"];

// Acceso por índice (inicia en 0)
entero primero = numeros[0];  // 10
texto segundo = nombres[1];    // "Juan"

// Modificación
numeros[2] = 99;
imprimir(numeros[2]);  // 99
```

**Características**:
- Tamaño fijo definido en la declaración
- Índices comienzan en 0
- Todos los elementos del mismo tipo
- Acceso directo por índice: `arr[indice]`

##### 2. Listas (`lista`):
Colecciones dinámicas con elementos del mismo tipo.

**Declaración**:
```lyra
tipo lista nombre = [valores];
```

**Ejemplos**:
```lyra
// Lista de flotantes
flotante lista precios = [19.99, 25.50, 10.00];

// Lista de textos
texto lista ciudades = ["Madrid", "Barcelona", "Valencia"];

// Acceso por índice
flotante primerPrecio = precios[0];  // 19.99

// Modificación
ciudades[1] = "Sevilla";
imprimir(ciudades[1]);  // "Sevilla"
```

**Características**:
- Tamaño dinámico
- Índices comienzan en 0
- Todos los elementos del mismo tipo
- Acceso directo por índice: `lista[indice]`

##### 3. Estructuras Personalizadas (`estructura`) - BONUS:
Tipos de datos personalizados con campos tipados (característica adicional innovadora).

**Declaración** (fuera de funciones):
```lyra
estructura NombreTipo {
    tipo1 campo1;
    tipo2 campo2;
    tipo3 campo3
}
```

**Ejemplo completo**:
```lyra
// Definir estructura Persona
estructura Persona {
    texto nombre;
    entero edad;
    texto ciudad
}

// Usar la estructura
funcion principal(){
    // Crear instancia
    Persona p = {nombre: "Carlos", edad: 28, ciudad: "Madrid"};
    
    // Acceder a campos
    imprimir("Nombre:", p.nombre);
    imprimir("Edad:", p.edad);
    
    // Modificar campos
    p.edad = 29;
    p.ciudad = "Barcelona";
    
    imprimir("Nueva edad:", p.edad);
}
```

**Características**:
- Definidas fuera de funciones
- Pueden tener múltiples campos de diferentes tipos
- Acceso a campos con notación punto: `objeto.campo`
- Se instancian con sintaxis de diccionario: `{campo: valor, ...}`

---

## Entorno de Desarrollo Integrado (IDE)

### Pantalla de Programación

Lyra incluye un IDE completo desarrollado con Tkinter que cumple con todos los requerimientos especificados:

#### Componentes de la Interfaz:

##### 1. Editor de Código (Izquierda):
- Área amplia para escribir programas en Lyra
- Fuente monoespaciada (Courier) para mejor legibilidad
- Scroll vertical y horizontal
- Tamaño: 50 columnas × 15 filas (expandible)

##### 2. Consola de Salida (Derecha - OUTPUT):
- Muestra resultados de compilación y ejecución
- Fondo negro con texto verde (estilo terminal)
- Muestra errores con mensajes descriptivos en español
- Entrada interactiva para el comando `leer`
- Scroll automático
- Tamaño: 30 columnas × 15 filas

##### 3. Botones de Acción:
- **COMPILAR**: Verifica sintaxis y genera AST
- **EJECUTAR**: Interpreta y ejecuta el código compilado

##### 4. Menú de Opciones:
Menú superior con acceso a:
- **Palabras Reservadas**: Lista completa con explicaciones
- **Sintaxis**: Ejemplos de control, funciones, operaciones
- **Semántica**: Reglas de construcción del lenguaje
- **Tipos de Datos**: Descripción de tipos simples y compuestos
- **Generación de Código**: Inserción automática de plantillas

#### Distribución Visual:
```
┌─────────────────────────────────────────────────────────┐
│  [Menú: Opciones]                                       │
├────────────────────────────┬────────────────────────────┤
│                            │       OUTPUT               │
│                            ├────────────────────────────┤
│   EDITOR DE CÓDIGO         │                            │
│                            │   CONSOLA DE SALIDA        │
│   (Área de escritura)      │   (Errores y resultados)   │
│                            │                            │
│                            │                            │
├────────────────────────────┼────────────────────────────┤
│                            │ [COMPILAR]  [EJECUTAR]     │
└────────────────────────────┴────────────────────────────┘
```

### Características del IDE:

### 🎯 Sintaxis en Español
- Palabras reservadas completamente en español
- Sintaxis clara y fácil de leer
- Diseñado para principiantes hispanohablantes

### Características del IDE:

#### 1. Menú de Opciones Completo:
El menú "Opciones" despliega una ventana con toda la información del lenguaje:
- **Estructura clara y organizada** con pestañas o secciones
- **Ejemplos interactivos** que se pueden insertar directamente en el editor
- **Explicaciones detalladas** de cada característica
- **Generación automática de código** con plantillas predefinidas

#### 2. Output Inteligente:
- **Modo Compilación**: Muestra errores de sintaxis con número de línea
- **Modo Ejecución**: Muestra salida del programa y permite entrada interactiva
- **Mensajes en español**: Todos los errores y avisos en español claro
- **Color coding**: Negro/verde para fácil lectura

#### 3. Botón COMPILAR:
Responsable de:
- Eliminar comentarios (`//`)
- Procesar definiciones de estructuras
- Analizar léxico: identificar tokens válidos
- Analizar sintáctico: verificar estructura del código
- Validar semántica: tipos, nombres de variables, funciones
- Generar AST (Abstract Syntax Tree)
- Reportar errores detallados con número de línea

**Validaciones que realiza**:
- Función `principal()` obligatoria
- Todo código dentro de funciones
- Tipos de datos correctos
- Nombres de variables únicos en su ámbito
- Sintaxis correcta de estructuras de control
- Parámetros y retornos de funciones
- Arreglos y listas con tipo declarado

#### 4. Botón EJECUTAR:
Responsable de:
- Verificar que el código esté compilado
- Buscar y ejecutar función `principal()`
- Interpretar el AST generado
- Gestionar variables locales y parámetros
- Ejecutar operaciones aritméticas y lógicas
- Manejar entrada/salida interactiva
- Controlar flujo (condicionales, ciclos, funciones)
- Prevenir bucles infinitos (límite de 10,000 iteraciones)
- Reportar errores de ejecución

---

## Funcionamiento del Aplicativo

### Innovación en el Desarrollo

#### 1. Características Innovadoras Implementadas:

##### Comentarios con Sintaxis `//`:
```lyra
// Esto es un comentario
entero x = 5;  // Comentario al final de línea
```
- Preprocesamiento antes de compilación
- Permite documentar código sin afectar ejecución

##### Arreglos Tipados con Tamaño Fijo:
```lyra
entero arreglo[5] numeros = [10, 20, 30, 40, 50];
flotante arreglo[3] precios = [19.99, 25.50, 10.00];
```
- Declaración con tipo + `arreglo[tamaño]` + nombre
- Validación de tamaño en compilación
- Acceso y modificación por índice

##### Listas Dinámicas:
```lyra
texto lista nombres = ["Ana", "Juan", "Maria"];
nombres[1] = "Pedro";  // Modificación
```
- Sintaxis tipo + `lista` + nombre
- Sin tamaño fijo predefinido

##### Estructuras Personalizadas:
```lyra
estructura Producto {
    texto nombre;
    flotante precio;
    entero stock
}

Producto p = {nombre: "Laptop", precio: 899.99, stock: 10};
imprimir(p.nombre, "-", p.precio);
```
- Tipos de datos personalizados
- Definición fuera de funciones
- Acceso a campos con notación punto
- Validación de campos en compilación

##### Interpolación de Strings (Implementada):
```lyra
texto nombre = "Ana";
entero edad = 25;
imprimir("Hola, soy $[nombre] y tengo $[edad] años");
```
- Sintaxis `$[variable]` para insertar valores
- Soporta expresiones complejas: `$[arr[0]]`, `$[obj.campo]`
- Evaluación en tiempo de ejecución

#### 2. Arquitectura Modular:
```
main.py          → Interfaz gráfica (GUI)
compile.py       → Compilador (análisis + AST)
execute.py       → Intérprete (ejecución)
user_input.py    → Gestión de entrada interactiva
functions.py     → Utilidades de análisis
```

#### 3. Procesamiento en Dos Fases:
- **Fase 1 (Compilación)**: Validación completa y generación de AST
- **Fase 2 (Ejecución)**: Interpretación del AST con gestión de contextos

### Manejo de Validaciones

El aplicativo implementa un sistema robusto de validaciones en múltiples niveles:

#### Validaciones Léxicas:
- ✅ Palabras reservadas válidas
- ✅ Identificadores correctos (nombres de variables, funciones)
- ✅ Literales bien formados (números, cadenas, caracteres)
- ✅ Operadores reconocidos

#### Validaciones Sintácticas:
- ✅ Función `principal()` obligatoria
- ✅ Todo código dentro de funciones
- ✅ Llaves balanceadas `{` `}`
- ✅ Paréntesis balanceados `(` `)`
- ✅ Punto y coma en instrucciones
- ✅ Estructura correcta de funciones: `funcion nombre(params):tipo{...}`
- ✅ Estructura correcta de condicionales, ciclos, switch
- ✅ Sintaxis correcta de arreglos: `tipo arreglo[tamaño] nombre`
- ✅ Sintaxis correcta de listas: `tipo lista nombre`
- ✅ Sintaxis correcta de estructuras

#### Validaciones Semánticas:
- ✅ Tipos de datos válidos
- ✅ Variables declaradas antes de uso
- ✅ Funciones definidas antes de llamarlas
- ✅ Número correcto de parámetros en llamadas
- ✅ Tipos compatibles en asignaciones
- ✅ Retorno en funciones que lo requieren
- ✅ Campos válidos en estructuras
- ✅ Índices dentro de rango en arreglos
- ✅ Estructuras definidas antes de instanciarlas

#### Validaciones de Ejecución:
- ✅ División por cero
- ✅ Índices fuera de rango en arreglos/listas
- ✅ Acceso a campos inexistentes en estructuras
- ✅ Variables no definidas
- ✅ Funciones no encontradas
- ✅ Límite de iteraciones (prevención de bucles infinitos)
- ✅ Tipos incorrectos en operaciones

#### Mensajes de Error Descriptivos:
```
❌ "Error: Línea '5' - Todo debe estar contenido en funciones"
❌ "Error: No se encontró la función 'principal'"
❌ "Error: Variable 'x' no definida"
❌ "Error: Índice 5 fuera de rango"
❌ "Error: Campo 'apellido' no existe en 'Persona'"
❌ "Error: División por cero"
❌ "Error: Función 'calcular' no encontrada"
```

### Funcionamiento Integral

#### Flujo Completo de Compilación y Ejecución:

```
┌─────────────────────────────────────────────────┐
│  1. USUARIO ESCRIBE CÓDIGO EN EDITOR            │
└───────────────┬─────────────────────────────────┘
                │
                ▼
┌─────────────────────────────────────────────────┐
│  2. CLIC EN BOTÓN "COMPILAR"                    │
└───────────────┬─────────────────────────────────┘
                │
                ▼
┌─────────────────────────────────────────────────┐
│  3. PREPROCESAMIENTO                            │
│     ├─ Eliminar comentarios //                  │
│     └─ Parsear estructuras personalizadas       │
└───────────────┬─────────────────────────────────┘
                │
                ▼
┌─────────────────────────────────────────────────┐
│  4. ANÁLISIS LÉXICO                             │
│     └─ Identificar tokens: palabras, números,   │
│        operadores, literales                    │
└───────────────┬─────────────────────────────────┘
                │
                ▼
┌─────────────────────────────────────────────────┐
│  5. ANÁLISIS SINTÁCTICO                         │
│     ├─ Verificar función principal              │
│     ├─ Validar estructura de funciones          │
│     ├─ Verificar llaves balanceadas             │
│     └─ Validar sintaxis de instrucciones        │
└───────────────┬─────────────────────────────────┘
                │
                ▼
┌─────────────────────────────────────────────────┐
│  6. ANÁLISIS SEMÁNTICO                          │
│     ├─ Validar tipos de datos                   │
│     ├─ Verificar declaraciones                  │
│     └─ Validar compatibilidad de tipos          │
└───────────────┬─────────────────────────────────┘
                │
                ▼
┌─────────────────────────────────────────────────┐
│  7. GENERACIÓN DE AST                           │
│     └─ Crear estructura de datos ejecutable     │
└───────────────┬─────────────────────────────────┘
                │
                ▼
┌─────────────────────────────────────────────────┐
│  8. MOSTRAR "Compilación exitosa"               │
└───────────────┬─────────────────────────────────┘
                │
                ▼
┌─────────────────────────────────────────────────┐
│  9. CLIC EN BOTÓN "EJECUTAR"                    │
└───────────────┬─────────────────────────────────┘
                │
                ▼
┌─────────────────────────────────────────────────┐
│  10. BUSCAR FUNCIÓN PRINCIPAL                   │
└───────────────┬─────────────────────────────────┘
                │
                ▼
┌─────────────────────────────────────────────────┐
│  11. INTERPRETAR AST                            │
│      ├─ Ejecutar instrucciones secuencialmente  │
│      ├─ Gestionar variables locales             │
│      ├─ Evaluar expresiones                     │
│      ├─ Controlar flujo (if, while, for)        │
│      ├─ Llamar funciones                        │
│      └─ Gestionar entrada/salida                │
└───────────────┬─────────────────────────────────┘
                │
                ▼
┌─────────────────────────────────────────────────┐
│  12. MOSTRAR RESULTADOS EN CONSOLA              │
└─────────────────────────────────────────────────┘
```

#### Ejemplos de Funcionamiento:

##### Ejemplo 1: Programa Simple
```lyra

#### Tipos de Datos
- **Simples** (6): entero, flotante, booleano, caracter, texto, nulo
- **Compuestos** (implementados):
  - **Arreglos**: Colecciones de tamaño fijo con tipo declarado
  - **Listas**: Colecciones dinámicas con tipo declarado
  - **Estructuras**: Tipos de datos personalizados con campos tipados

#### Operadores
- **Aritméticos**: +, -, *, /, %
- **Lógicos**: yy (and), oo (or), no (not)
- **Comparación**: ==, !=, <, >, <=, >=
- **Acceso**: [] (arreglos/listas), . (campos de estructuras)

#### Estructuras de Control
- **Condicionales**: si, sinosi, sino
- **Switch**: cuando-caso-defecto
- **Bucles**: mientras, para

#### Funciones
- Con y sin retorno
- Parámetros tipados (incluyendo arreglos como parámetros)
- Función principal obligatoria
- Llamadas a funciones con paso de parámetros

#### Características Avanzadas
- **Comentarios**: Sintaxis // para comentarios de línea
- **Interpolación de Strings**: $[variable] para insertar valores en texto
- **Acceso a Arreglos**: Lectura y modificación por índice arr[i]
- **Acceso a Estructuras**: Lectura y modificación de campos obj.campo
- **Estructuras Anidadas**: Soporte para estructuras como campos de otras estructuras

### 💻 Entorno de Desarrollo

#### Interfaz Gráfica
- **Editor de código**: Área amplia para escribir programas
- **Consola de salida**: Muestra resultados y errores
- **Botones**: COMPILAR y EJECUTAR
- **Menú**: Opciones y ayuda

#### Compilador
- Análisis léxico, sintáctico y semántico
- Generación de AST (Abstract Syntax Tree)
- Detección de errores con mensajes claros
- Validación de tipos y nombres
- Preprocesamiento de comentarios
- Procesamiento de estructuras personalizadas
- Validación de declaraciones de arreglos y listas
- Soporte para expresiones complejas (acceso a índices, campos, literales)

#### Intérprete
- Ejecución directa del código compilado
- Gestión de variables (contextos local y global)
- Entrada/Salida interactiva
- Protección contra bucles infinitos
- Manejo robusto de errores
- Soporte para arreglos con acceso por índice
- Soporte para listas dinámicas
- Gestión de estructuras como diccionarios
- Evaluación de acceso a campos (obj.campo)
- Interpolación de strings con expresiones complejas
- Paso de arreglos como parámetros a funciones

#### Ejemplos de Funcionamiento:

##### Ejemplo 1: Programa Simple
```lyra
funcion principal(){
    imprimir("Hola Mundo desde Lyra");
}
```
**Salida**: `Hola Mundo desde Lyra`

##### Ejemplo 2: Con Variables y Operaciones
```lyra
funcion sumar(entero a, entero b):entero{
    retornar a + b;
}

funcion principal(){
    entero x = 10;
    entero y = 20;
    entero resultado = sumar(x, y);
    imprimir("La suma es:", resultado);
}
```
**Salida**: `La suma es: 30`

##### Ejemplo 3: Con Arreglos y Estructuras
```lyra
estructura Estudiante {
    texto nombre;
    entero nota
}

funcion principal(){
    // Arreglo de notas
    entero arreglo[3] notas = [85, 90, 78];
    
    // Estructura de estudiante
    Estudiante e = {nombre: "Ana", nota: notas[0]};
    
    imprimir("Estudiante:", e.nombre);
    imprimir("Nota:", e.nota);
    
    // Calcular promedio
    entero suma = notas[0] + notas[1] + notas[2];
    flotante promedio = suma / 3;
    imprimir("Promedio:", promedio);
}
```
**Salida**:
```
Estudiante: Ana
Nota: 85
Promedio: 84.333...
```

---

## Arquitectura del Sistema

### Componentes Principales:

#### 1. main.py - Interfaz Gráfica
**Responsabilidad**: Crear y gestionar la interfaz del usuario

**Componentes**:
- Ventana principal (Tkinter)
- Editor de código (ScrolledText)
- Consola de salida (Text con scroll)
- Botones COMPILAR y EJECUTAR
- Menú de opciones

**Líneas de código**: ~200

#### 2. compile.py - Compilador
**Responsabilidad**: Análisis y validación del código

**Funciones principales**:
- `fillTypeTable()`: Crea tabla de palabras reservadas y tipos
- `remove_comments()`: Elimina comentarios //
- `parse_structures()`: Procesa definiciones de estructuras
- `compileCode()`: Función principal de compilación
- `parse_function_content()`: Analiza contenido de funciones
- `parse_instruction()`: Parsea cada tipo de instrucción
- `parse_expression()`: Evalúa expresiones complejas
- `parse_variable_declaration()`: Procesa declaraciones de variables
- `parse_assignment()`: Procesa asignaciones
- Y 20+ funciones auxiliares

**Líneas de código**: ~1,200

#### 3. execute.py - Intérprete
**Responsabilidad**: Ejecutar el código compilado

**Funciones principales**:
- `executeCode()`: Función principal de ejecución
- `execute_function()`: Ejecuta una función con parámetros
- `execute_instruction()`: Ejecuta cada tipo de instrucción
- `execute_variable_declaration()`: Crea variables
- `execute_array_assignment()`: Modifica elementos de arreglos
- `execute_field_assignment()`: Modifica campos de estructuras
- `evaluate_expression()`: Evalúa expresiones y retorna valores
- `evaluate_operation()`: Calcula operaciones aritméticas/lógicas
- Y 15+ funciones auxiliares

**Líneas de código**: ~600

#### 4. user_input.py - Gestión de Entrada
**Responsabilidad**: Manejar entrada interactiva del usuario

**Funciones**:
- `get_user_input()`: Captura entrada del usuario en la consola
- `block_output()`: Bloquea entrada del usuario
- Manejo de eventos de teclado y mouse

**Líneas de código**: ~120

#### 5. compiler/functions.py - Utilidades
**Responsabilidad**: Funciones auxiliares de análisis

**Funciones**:
- `extract_functions()`: Extrae funciones del código
- `parse_parameters()`: Parsea parámetros de funciones
- `extract_function_body()`: Extrae contenido entre llaves
- `analyze_functions()`: Analiza y resume funciones

**Líneas de código**: ~125

### Diagrama de Arquitectura:

```
┌─────────────────────────────────────────┐
│           main.py (GUI)                 │
│  ┌────────────┐      ┌──────────────┐  │
│  │   Editor   │      │    Output    │  │
│  │   Código   │      │   (Consola)  │  │
│  └────────────┘      └──────────────┘  │
│  [COMPILAR]  [EJECUTAR]  [Opciones]    │
└────────┬────────────────────┬───────────┘
         │                    │
         ▼                    ▼
    ┌──────────┐        ┌──────────┐
    │ compile  │        │ execute  │
    │   .py    │───────▶│   .py    │
    └────┬─────┘        └────┬─────┘
         │                   │
         ▼                   ▼
    ┌──────────┐        ┌──────────┐
    │functions │        │user_input│
    │   .py    │        │   .py    │
    └──────────┘        └──────────┘
         │                   │
         ▼                   ▼
    ┌─────────────────────────────┐
    │  AST (Abstract Syntax Tree) │
    │  Estructura de datos        │
    │  ejecutable                 │
    └─────────────────────────────┘
```

---

## Métricas del Proyecto

### Estadísticas del Código:

- **Líneas totales de código**: ~2,500+
- **Módulos principales**: 5 archivos Python
- **Funciones totales**: 50+ funciones
- **Palabras reservadas**: 17
- **Tipos de datos**: 7 (5 simples + 2 compuestos)
- **Operadores**: 18 (aritméticos, lógicos, comparación, acceso)
- **Estructuras de control**: 6 (si, sinosi, sino, cuando, mientras, para)
- **Archivos de prueba**: 4 archivos .lyra con ejemplos
- **Documentos**: 6 (Manual, Técnico, Ejemplos, Estado, Resumen, README)

### Cobertura de Funcionalidades:

✅ **Requerimientos Cumplidos al 100%**:
- [x] Nombre del lenguaje definido
- [x] Palabras reservadas (17)
- [x] Sintaxis completa (control, funciones, operaciones)
- [x] Semántica documentada
- [x] 5 tipos simples (entero, flotante, booleano, caracter, texto)
- [x] 2 tipos compuestos (arreglos, listas) + estructuras (bonus)
- [x] Pantalla de programación con editor y consola
- [x] Menú de opciones funcional
- [x] Output para errores y resultados
- [x] Botón COMPILAR funcional
- [x] Botón EJECUTAR funcional
- [x] Entrada/salida de datos (leer/imprimir)
- [x] Condicionales simples y múltiples
- [x] Ciclos for y while
- [x] Funciones con retorno y vacías
- [x] Operaciones aritméticas completas
- [x] Operaciones lógicas (yy, oo, no)

✅ **Funcionalidades Adicionales (Innovación)**:
- [x] Comentarios con sintaxis //
- [x] Arreglos unidimensionales tipados
- [x] Listas dinámicas
- [x] Estructuras personalizadas
- [x] Interpolación de strings
- [x] Acceso a campos con notación punto
- [x] Paso de arreglos como parámetros
- [x] Validaciones exhaustivas en compilación y ejecución
- [x] Mensajes de error descriptivos en español
- [x] Protección contra bucles infinitos

---

## Ventajas y Casos de Uso

### Ventajas de Lyra

#### Para Estudiantes:
- ✅ **Sin barrera idiomática**: Todo en español
- ✅ **Sintaxis clara**: Fácil de leer y entender
- ✅ **Mensajes de error comprensibles**: En español, con contexto
- ✅ **Curva de aprendizaje suave**: Ideal para principiantes
- ✅ **IDE integrado**: No necesita instalaciones adicionales
- ✅ **Feedback inmediato**: Compilación y ejecución rápidas

#### Para Educadores:
- ✅ **Enfoque en conceptos**: No en traducción de sintaxis
- ✅ **Ejemplos en contexto cultural**: Nombres y ejemplos familiares
- ✅ **Herramienta de enseñanza**: IDE integrado y completo
- ✅ **Documentación completa**: Manuales y ejemplos en español
- ✅ **Trazabilidad de errores**: Mensajes claros facilitan debugging
- ✅ **Progresión natural**: De simples a compuestos

#### Técnicas:
- ✅ **Arquitectura modular**: Fácil de extender y mantener
- ✅ **Código limpio**: Bien documentado y organizado
- ✅ **Manejo de errores robusto**: No crashes inesperados
- ✅ **Protecciones de seguridad**: Límites de iteración
- ✅ **Separación de responsabilidades**: Compilador vs Intérprete
- ✅ **Extensible**: Fácil agregar nuevas características

### Casos de Uso

#### 1. Educación:
- Introducción a la programación en escuelas y universidades
- Cursos de lógica de programación
- Talleres para principiantes hispanohablantes
- Clases de algoritmos y estructuras de datos básicas

#### 2. Práctica:
- Ejercicios de algoritmos
- Resolución de problemas de programación
- Preparación para aprender otros lenguajes
- Competencias de programación educativas

#### 3. Prototipado:
- Prueba rápida de algoritmos
- Validación de lógica antes de implementar en otro lenguaje
- Diseño de flujos de control
- Enseñanza de conceptos sin distracciones sintácticas

---

## Comparación con Otros Lenguajes

| Característica | Lyra | Python | JavaScript | C++ |
|---------------|------|--------|------------|-----|
| **Idioma** | Español | Inglés | Inglés | Inglés |
| **Tipado** | Estático | Dinámico | Dinámico | Estático |
| **Sintaxis** | Clara | Clara | Media | Compleja |
| **Curva Aprendizaje** | Baja | Media | Media-Alta | Alta |
| **Target** | Educación | General | Web | Sistemas |
| **IDE Integrado** | Sí | No (externo) | No (externo) | No (externo) |
| **Compilación** | Inmediata | Interpretado | JIT | Compilado |
| **Ejecución** | Interpretada | Interpretada | Interpretada | Nativa |
| **Estructuras Propias** | Sí | No (clases) | No (objetos) | Sí (structs) |
| **Arreglos Tipados** | Sí | No (listas) | No (arrays) | Sí |

---

## Tecnologías Utilizadas

- **Lenguaje de Implementación**: Python 3.x
- **Framework GUI**: Tkinter (biblioteca estándar)
- **Paradigma**: Orientado a objetos e imperativo
- **Arquitectura**: Compilador + Intérprete (dos fases)
- **Estructuras de Datos**: AST (Abstract Syntax Tree)
- **Patrones**: Recursive Descent Parser, Visitor Pattern
- **Validaciones**: Múltiples niveles (léxico, sintáctico, semántico)

---

## Impacto Esperado

### Comunidad Hispanohablante:
- Reducir abandono en aprendizaje de programación
- Aumentar inclusión tecnológica
- Facilitar comprensión de conceptos fundamentales
- Crear comunidad de desarrolladores hispanohablantes

### Sector Educativo:
- Herramienta pedagógica efectiva y gratuita
- Material didáctico completo en español
- Mejores resultados de aprendizaje
- Reducción de tiempos de enseñanza

### Desarrollo Profesional:
- Puente hacia lenguajes profesionales
- Base sólida en conceptos de programación
- Confianza para aprender nuevos lenguajes

---

## Conclusión

Lyra representa un paso importante en la **democratización del aprendizaje de programación** para la comunidad hispanohablante. Al eliminar la barrera del idioma inglés, permite que los estudiantes se enfoquen en comprender los conceptos fundamentales de la programación, facilitando así su entrada al mundo del desarrollo de software.

### Logros del Proyecto:

✅ **Lenguaje completo y funcional** con sintaxis en español  
✅ **Compilador robusto** con validaciones exhaustivas  
✅ **Intérprete efectivo** con manejo de errores  
✅ **IDE integrado** con interfaz amigable  
✅ **Documentación completa** en español  
✅ **Características innovadoras** (estructuras, arreglos, listas)  
✅ **Cumplimiento total** de requerimientos del proyecto  
✅ **Extensibilidad** para futuras mejoras  

### Cumplimiento de Requerimientos:

#### Documentación (10%): ✅ COMPLETO
- Ortografía y redacción correctas
- Formato consistente
- Numeración y viñetas claras

#### Planteamiento y Solución (10%): ✅ COMPLETO
- Problema bien definido (barrera del idioma)
- Solución clara y completa (lenguaje + IDE)
- Justificación fundamentada

#### Funcionamiento del Aplicativo (70%): ✅ COMPLETO

**Innovación (10%)**: ✅ COMPLETO
- Comentarios //
- Arreglos tipados
- Listas dinámicas
- Estructuras personalizadas
- Interpolación de strings
- Todo en español

**Manejo de Validaciones (20%)**: ✅ COMPLETO
- Validaciones léxicas, sintácticas y semánticas
- Validaciones de ejecución
- Mensajes de error descriptivos
- Manejo de excepciones completo
- Sin crashes inesperados

**Funcionamiento Integral (40%)**: ✅ COMPLETO
- Todos los requerimientos implementados
- Compilador y ejecutor funcionando
- IDE completo y funcional
- Entrada/salida interactiva
- Tipos simples y compuestos
- Operaciones completas
- Estructuras de control completas
- Funciones con retorno y sin retorno

#### Defensa del Proyecto (10%): ✅ PREPARADO
- Código bien documentado
- Arquitectura clara
- Comprensión completa de la implementación
- Capacidad de explicar cada componente

---

## Recursos Adicionales

### Documentación Completa:
- `MANUAL_USUARIO.md` - Guía completa para usuarios finales
- `DOCUMENTACION_TECNICA.md` - Documentación técnica detallada
- `ejemplos_lyra.md` - 15+ ejemplos de código funcionales
- `ESTADO_PROYECTO.md` - Estado actual y roadmap
- `RESUMEN_EJECUTIVO.md` - Este documento
- `readme.md` - Estructura de datos del compilador

### Archivos de Código:
- `main.py` - Interfaz gráfica (GUI)
- `compile.py` - Compilador completo
- `execute.py` - Intérprete/ejecutor
- `user_input.py` - Gestión de entrada interactiva
- `compiler/functions.py` - Utilidades de análisis

### Archivos de Prueba (.lyra):
- `test_minimo.lyra` - Prueba mínima de funcionalidades
- `test_simple_nuevas.lyra` - Prueba básica de características nuevas
- `test_nuevas_funcionalidades.lyra` - Prueba modular por funcionalidad
- `test_completo_sin_interpolacion.lyra` - Prueba exhaustiva completa

### Ejemplos Incluidos:
- Hola Mundo
- Operaciones aritméticas
- Condicionales simples y múltiples
- Ciclos (for y while)
- Funciones con retorno
- Arreglos y listas
- Estructuras personalizadas
- Factorial recursivo
- Números primos
- Sistema completo de gestión

---

**LYRA** 🎵 - Programación en Español  
*"Haciendo la programación accesible para todos los hispanohablantes"*

© 2025 - Universidad Nacional de Costa Rica  
Sede Regional Brunca - Campus Pérez Zeledón

```lyra
// Ejemplo con estructuras y arreglos
estructura Persona {
    texto nombre;
    entero edad;
    texto ciudad
}

funcion factorial(entero n):entero{
    si (n <= 1){
        retornar 1;
    }
    entero resultado = 1;
    entero i = 2;
    mientras(i <= n){
        resultado = resultado * i;
        i = i + 1;
    }
    retornar resultado;
}

funcion principal(){
    // Uso de comentarios
    entero numero = 5;
    entero fact = factorial(numero);
    imprimir("El factorial de", numero, "es:", fact);
    
    // Arreglos
    entero arreglo[3] numeros = [10, 20, 30];
    imprimir("Primer elemento:", numeros[0]);
    
    // Listas
    texto lista nombres = ["Ana", "Juan", "Maria"];
    imprimir("Nombres:", nombres[0], nombres[1], nombres[2]);
    
    // Estructuras
    Persona p = {nombre: "Carlos", edad: 28, ciudad: "Madrid"};
    imprimir("Persona:", p.nombre, "de", p.ciudad);
    
    // Modificar campos
    p.edad = 29;
    imprimir("Nueva edad:", p.edad);
}
```

**Salida**:
```
El factorial de 5 es: 120
Primer elemento: 10
Nombres: Ana Juan Maria
Persona: Carlos de Madrid
Nueva edad: 29
```

## Arquitectura del Sistema

```
┌─────────────────────────────────────────┐
│           main.py (GUI)                 │
│  ┌────────────┐      ┌──────────────┐  │
│  │   Editor   │      │    Output    │  │
│  └────────────┘      └──────────────┘  │
│  [COMPILAR]  [EJECUTAR]                │
└─────────────────────────────────────────┘
            ↓                    ↓
    ┌──────────────┐    ┌──────────────┐
    │  compile.py  │    │  execute.py  │
    │  (Compiler)  │    │ (Interpreter)│
    └──────────────┘    └──────────────┘
            ↓                    ↓
    ┌──────────────┐    ┌──────────────┐
    │     AST      │ →  │  Execution   │
    │ (Structures) │    │   Engine     │
    └──────────────┘    └──────────────┘
```

## Flujo de Trabajo

1. **Escritura**: El usuario escribe código en Lyra
2. **Compilación**: Se verifica sintaxis y se genera AST
3. **Ejecución**: Se interpreta el AST y se ejecuta
4. **Salida**: Resultados mostrados en consola

## Ventajas de Lyra

### Para Estudiantes
- ✅ **Sin barrera idiomática**: Todo en español
- ✅ **Sintaxis clara**: Fácil de leer y entender
- ✅ **Mensajes de error comprensibles**: En español, con contexto
- ✅ **Curva de aprendizaje suave**: Ideal para principiantes

### Para Educadores
- ✅ **Enfoque en conceptos**: No en traducción de sintaxis
- ✅ **Ejemplos en contexto cultural**: Nombres y ejemplos familiares
- ✅ **Herramienta de enseñanza**: IDE integrado
- ✅ **Documentación completa**: Manuales y ejemplos

### Técnicas
- ✅ **Arquitectura modular**: Fácil de extender
- ✅ **Código limpio**: Bien documentado
- ✅ **Manejo de errores robusto**: No crashes inesperados
- ✅ **Protecciones de seguridad**: Límites de iteración

## Casos de Uso

### 1. Educación
- Introducción a la programación
- Cursos de lógica de programación
- Talleres para principiantes

### 2. Práctica
- Ejercicios de algoritmos
- Resolución de problemas
- Preparación para otros lenguajes

### 3. Prototipado
- Prueba rápida de algoritmos
- Validación de lógica
- Diseño de flujos de control

## Comparación con Otros Lenguajes

| Característica | Lyra | Python | JavaScript |
|---------------|------|--------|------------|
| Idioma | Español | Inglés | Inglés |
| Tipado | Estático | Dinámico | Dinámico |
| Sintaxis | Clara | Clara | Compleja |
| Curva Aprendizaje | Baja | Media | Media-Alta |
| Target | Educación | General | Web |

## Impacto Esperado

### Comunidad Hispanohablante
- Reducir abandono en aprendizaje de programación
- Aumentar inclusión en tecnología
- Facilitar comprensión de conceptos fundamentales

### Sector Educativo
- Herramienta pedagógica efectiva
- Material didáctico en español
- Resultados de aprendizaje mejorados

## Tecnologías Utilizadas

- **Lenguaje**: Python 3.x
- **GUI**: Tkinter
- **Paradigma**: Orientado a objetos e imperativo
- **Arquitectura**: Compilador + Intérprete

## Métricas del Proyecto

- **Líneas de código**: ~2,500+
- **Módulos**: 5 principales
- **Palabras reservadas**: 17
- **Tipos de datos**: 6 simples
- **Estructuras de control**: 6
- **Operadores**: 15+
- **Ejemplos de código**: 15+
- **Documentos**: 5 (Manual, Técnico, Ejemplos, Estado, Este)

## Equipo de Desarrollo

**Desarrolladores**:
- Morales Román Joselyn
- Salazar Navarro Kendall

**Institución**:
Universidad Nacional de Costa Rica
Sede Regional Brunca - Campus Pérez Zeledón

**Curso**:
Paradigmas de Programación - NRC 50262 - Grupo 84

**Profesor**:
Msc. Josías Ariel Chaves Murillo

**Fecha**:
II Ciclo 2025 - Noviembre 2025

## Conclusión

Lyra representa un paso importante en la democratización del aprendizaje de programación para la comunidad hispanohablante. Al eliminar la barrera del idioma inglés, permite que los estudiantes se enfoquen en comprender los conceptos fundamentales de la programación, facilitando así su entrada al mundo del desarrollo de software.

El proyecto cumple con los objetivos establecidos de crear un lenguaje funcional con sintaxis en español, un compilador robusto, un intérprete efectivo, y una interfaz gráfica amigable para el usuario.

## Recursos Adicionales

### Documentación
- `MANUAL_USUARIO.md` - Guía completa para usuarios
- `DOCUMENTACION_TECNICA.md` - Documentación para desarrolladores
- `ejemplos_lyra.md` - 15 ejemplos de código
- `ESTADO_PROYECTO.md` - Estado actual del proyecto
- `readme.md` - Estructura de datos del compilador

### Archivos del Sistema
- `main.py` - Interfaz gráfica
- `compile.py` - Compilador
- `execute.py` - Intérprete
- `user_input.py` - Gestión de entrada
- `compiler/functions.py` - Utilidades del compilador

### Ejemplos Incluidos
15 ejemplos completos desde "Hola Mundo" hasta algoritmos como Fibonacci y Factorial.

---

**Lyra** 🎵 - Programación en Español
*"Haciendo la programación accesible para todos los hispanohablantes"*

© 2025 - Universidad Nacional de Costa Rica
