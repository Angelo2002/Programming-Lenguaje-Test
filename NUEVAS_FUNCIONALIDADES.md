# Nuevas Funcionalidades Implementadas en Lyra

## 1. Comentarios de Línea (`//`)

Ahora puedes agregar comentarios en tu código usando `//`. Todo lo que aparezca después de `//` en una línea será ignorado por el compilador.

```lyra
// Este es un comentario
funcion principal(){
    entero x = 10;  // Declarar variable x
    imprimir(x);    // Mostrar valor
}
```

## 2. Arreglos Unidimensionales

Los arreglos son colecciones de elementos del mismo tipo con tamaño fijo. Puedes acceder y modificar elementos usando índices `[]`.

### Declaración:
```lyra
// Declarar arreglo de tamaño 5 con tipo entero
entero arreglo[5] numeros = [10, 20, 30, 40, 50];

// Declarar arreglo vacío de tipo flotante
flotante arreglo[10] datos;
```

### Acceso y Modificación:
```lyra
// Leer elemento
entero primero = numeros[0];  // 10
entero tercero = numeros[2];  // 30

// Modificar elemento
numeros[1] = 99;
```

### Ejemplo Completo:
```lyra
funcion principal(){
    entero arreglo[3] edades = [20, 25, 30];
    
    imprimir("Primera edad:", edades[0]);
    
    // Modificar
    edades[0] = 21;
    imprimir("Edad modificada:", edades[0]);
    
    // Usar en bucle
    para(entero i = 0; i < 3; i = i + 1){
        imprimir("Edad en posicion", i, ":", edades[i]);
    }
}
```

## 3. Listas

Las listas son colecciones dinámicas que pueden contener elementos del mismo tipo. Se declaran y usan de forma similar a los arreglos pero sin tamaño fijo.

### Declaración:
```lyra
// Declarar lista con valores de tipo texto
texto lista colores = ["rojo", "azul", "verde"];

// Declarar lista vacía de tipo entero
entero lista datos;
```

### Uso:
```lyra
funcion principal(){
    texto lista nombres = ["Ana", "Juan", "Maria"];
    
    imprimir("Primer nombre:", nombres[0]);
    imprimir("Segundo nombre:", nombres[1]);
    
    // Modificar elemento
    nombres[0] = "Carlos";
}
```

## 4. Estructuras Personalizadas (Registros)

Las estructuras permiten crear tipos de datos personalizados que agrupan múltiples campos de diferentes tipos.

### Definición:
```lyra
estructura Persona {
    texto nombre;
    entero edad;
    texto ciudad
}

estructura Punto {
    entero x;
    entero y
}
```

### Uso:
```lyra
funcion principal(){
    // Crear instancia de estructura
    Persona p = {nombre: "Juan", edad: 25, ciudad: "Madrid"};
    
    // Acceder a campos
    imprimir("Nombre:", p.nombre);
    imprimir("Edad:", p.edad);
    
    // Modificar campos
    p.edad = 26;
    p.ciudad = "Barcelona";
    
    imprimir("Nueva edad:", p.edad);
}
```

### Ejemplo con Punto:
```lyra
estructura Punto {
    entero x;
    entero y
}

funcion principal(){
    Punto origen = {x: 0, y: 0};
    Punto destino = {x: 10, y: 20};
    
    imprimir("Origen X:", origen.x, "Y:", origen.y);
    imprimir("Destino X:", destino.x, "Y:", destino.y);
    
    // Calcular distancia Manhattan
    entero distX = destino.x - origen.x;
    entero distY = destino.y - origen.y;
    entero distancia = distX + distY;
    
    imprimir("Distancia:", distancia);
}
```

## 5. Interpolación de Strings

Puedes insertar valores de variables directamente en strings usando la sintaxis `$[variable]`.

### Sintaxis:
```lyra
texto nombre = "Carlos";
entero edad = 25;

imprimir("Hola, soy $[nombre] y tengo $[edad] anos");
// Salida: Hola, soy Carlos y tengo 25 anos
```

### Con Expresiones:
```lyra
// Variables simples
entero x = 10;
imprimir("El valor de x es $[x]");

// Acceso a arreglos
entero arreglo[3] nums = [1, 2, 3];
imprimir("El segundo numero es $[nums[1]]");

// Acceso a campos de estructuras
Persona p = {nombre: "Ana", edad: 30, ciudad: "Lima"};
imprimir("$[p.nombre] tiene $[p.edad] anos y vive en $[p.ciudad]");

// Con operaciones
entero a = 5;
entero b = 3;
entero suma = a + b;
imprimir("$[a] + $[b] = $[suma]");
```

### Ejemplo Completo:
```lyra
funcion principal(){
    texto usuario = "Admin";
    entero intentos = 3;
    flotante saldo = 150.50;
    
    imprimir("Bienvenido, $[usuario]!");
    imprimir("Te quedan $[intentos] intentos");
    imprimir("Tu saldo actual es: $[saldo]");
    
    // Con condicionales
    si (intentos > 0){
        imprimir("Aun tienes $[intentos] oportunidades");
    }
}
```

## Restricciones Importantes

1. **Profundidad de Anidamiento**: El lenguaje soporta hasta 2 niveles de profundidad:
   - Nivel 1: Dentro de funciones puedes tener condicionales, bucles, etc.
   - Nivel 2: Dentro de condicionales/bucles puedes declarar variables, hacer cálculos, imprimir, pero NO anidar más condicionales o funciones.

2. **Tipos de Datos en Estructuras**: Los campos de las estructuras solo pueden ser de tipos básicos (entero, flotante, booleano, caracter, texto) u otras estructuras ya definidas.

3. **Índices de Arreglos**: Los índices deben ser enteros y estar dentro del rango válido (0 a tamaño-1).

## Ejemplos de Uso Completo

### Ejemplo 1: Sistema de Estudiantes
```lyra
estructura Estudiante {
    texto nombre;
    entero edad;
    flotante promedio
}

funcion principal(){
    lista estudiantes = [
        {nombre: "Ana", edad: 20, promedio: 8.5},
        {nombre: "Juan", edad: 22, promedio: 7.8}
    ];
    
    imprimir("=== LISTA DE ESTUDIANTES ===");
    
    para(entero i = 0; i < 2; i = i + 1){
        imprimir("Estudiante: $[estudiantes[i].nombre]");
        imprimir("Edad: $[estudiantes[i].edad]");
        imprimir("Promedio: $[estudiantes[i].promedio]");
        imprimir("---");
    }
}
```

### Ejemplo 2: Gestión de Inventario
```lyra
estructura Producto {
    texto nombre;
    entero cantidad;
    flotante precio
}

funcion principal(){
    arreglo[3] inventario = [
        {nombre: "Laptop", cantidad: 10, precio: 800.00},
        {nombre: "Mouse", cantidad: 50, precio: 15.50},
        {nombre: "Teclado", cantidad: 30, precio: 45.00}
    ];
    
    imprimir("=== INVENTARIO ===");
    
    para(entero i = 0; i < 3; i = i + 1){
        imprimir("Producto: $[inventario[i].nombre]");
        imprimir("Stock: $[inventario[i].cantidad] unidades");
        imprimir("Precio: $[inventario[i].precio]");
        
        si (inventario[i].cantidad < 20){
            imprimir("¡ALERTA! Stock bajo");
        }
        imprimir("");
    }
}
```

## Notas Técnicas

- Los comentarios `//` se eliminan durante la fase de compilación
- Los arreglos tienen tamaño fijo definido en la declaración
- Las listas son internamente arrays dinámicos de Python
- Las estructuras se implementan como diccionarios de Python
- La interpolación se procesa en tiempo de ejecución
- Todos los accesos a índices y campos se validan en tiempo de ejecución

## Testing

Para probar las nuevas funcionalidades, ejecuta:
- `test_simple_nuevas.lyra` - Prueba básica de todas las características
- `test_nuevas_funcionalidades.lyra` - Prueba completa con múltiples escenarios
