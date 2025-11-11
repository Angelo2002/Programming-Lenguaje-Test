import tkinter as tk
from tkinter import scrolledtext

from compile import compileCode
from execute import executeCode

def insert_code(code):
    position = code_area.index(tk.INSERT)
    code_area.insert(position, code)

def show_options():
    options = tk.Toplevel(window)
    options.title("Opciones - Ejemplos de Codigo")
    options.geometry("500x450")
    
    # Frame con scrollbar para los botones
    canvas = tk.Canvas(options)
    scrollbar = tk.Scrollbar(options, orient="vertical", command=canvas.yview)
    scrollable_frame = tk.Frame(canvas)
    
    scrollable_frame.bind(
        "<Configure>",
        lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
    )
    
    canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
    canvas.configure(yscrollcommand=scrollbar.set)
    
    tk.Label(scrollable_frame, text="Insertar codigo:", font=("Arial", 12, "bold")).pack(pady=10)
    
    codes = {
        "Funcion simple": '''funcion saludar():texto{
    retornar "Hola Mundo";
}''',
        "Funcion con parametros": '''funcion sumar(entero a, entero b):entero{
    entero resultado = a + b;
    retornar resultado;
}''',
        "Declaracion de variables": '''entero numero = 10;
texto mensaje = "Hola";
flotante precio = 99.99;
booleano activo = verdadero;''',
        "Arreglo": '''entero arreglo[5] numeros = [1, 2, 3, 4, 5];
imprimir("Primer elemento:", numeros[0]);
numeros[0] = 100;''',
        "Lista": '''texto lista palabras = ["hola", "mundo", "lyra"];
imprimir("Primera palabra:", palabras[0]);''',
        "Estructura": '''estructura Persona {
    texto nombre;
    entero edad
}

funcion principal(){
    Persona p = {nombre: "Juan", edad: 30};
    imprimir("Nombre:", p.nombre);
    imprimir("Edad:", p.edad);
}''',
        "Condicional if": '''si (numero > 10){
    imprimir("Mayor que 10");
}
sino {
    imprimir("Menor o igual a 10");
}''',
        "Bucle while": '''entero contador = 0;
mientras(contador < 5){
    imprimir("Contador:", contador);
    contador = contador + 1;
}''',
        "Bucle for": '''para(entero i = 0; i < 10; i = i + 1){
    imprimir("Iteracion:", i);
}''',
        "Switch/cuando": '''cuando (dia){
    caso 1:
        imprimir("Lunes");
        terminar;
    caso 2:
        imprimir("Martes");
        terminar;
    defecto:
        imprimir("Otro dia");
        terminar;
}''',
        "Leer entrada": '''imprimir("Ingrese su nombre:");
texto nombre = leer;
imprimir("Hola,", nombre);''',
        "Funcion principal": '''funcion principal(){
    imprimir("Hola Mundo desde Lyra");
}''',
    }
    
    for name, code in codes.items():
        tk.Button(scrollable_frame, text=name, 
                 command=lambda c=code: [insert_code(c), options.destroy()],
                 width=30, anchor="w").pack(pady=2, padx=10, fill="x")
    
    canvas.pack(side="left", fill="both", expand=True)
    scrollbar.pack(side="right", fill="y")

# Main window
window = tk.Tk()
window.title("Code Editor")
window.geometry("700x450")

# Menu
menubar = tk.Menu(window)
window.config(menu=menubar)

menubar.add_command(label="Opciones", command=show_options)

# Main frame
main_frame = tk.Frame(window)
main_frame.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)

# Use a PanedWindow so the user can resize between code and output areas
paned = tk.PanedWindow(main_frame, orient=tk.HORIZONTAL)
paned.pack(fill=tk.BOTH, expand=True)

# Left pane: code area
left_frame = tk.Frame(paned)
code_area = scrolledtext.ScrolledText(left_frame, width=60, height=20, font=("Courier", 10))
code_area.pack(fill=tk.BOTH, expand=True, padx=(0,5))
paned.add(left_frame)

# Right pane: output and controls
right_frame = tk.Frame(paned)
paned.add(right_frame)

# Output area (will expand to fill right pane)
tk.Label(right_frame, text="OUTPUT").pack(anchor='nw')
output = tk.Text(right_frame, width=40, height=20, bg="black", fg="green", 
                insertbackground="white", font=("Consolas", 9))
output.pack(fill=tk.BOTH, expand=True, pady=(5,10))

# Buttons frame anchored at bottom of right pane
button_frame = tk.Frame(right_frame)
button_frame.pack(fill=tk.X, side=tk.BOTTOM)

tk.Button(button_frame, text="COMPILAR", command=lambda: compileCode(output,code_area,tk), width=10).pack(side=tk.LEFT, padx=2)
tk.Button(button_frame, text="EJECUTAR", command=lambda: executeCode(output,code_area,tk), width=10).pack(side=tk.LEFT, padx=2)

# Initial code
initial_code = '''// Demostracion completa de Lyra - Lenguaje en Espanol
// Incluye: Arreglos, Listas, Estructuras, Comentarios

// Estructura para almacenar informacion de productos
estructura Producto {
    texto nombre;
    flotante precio;
    entero stock
}

// Estructura para estudiantes
estructura Estudiante {
    texto nombre;
    flotante promedio;
    texto estado
}

// Funcion para calcular promedio de arreglo fijo
funcion promedioArreglo(entero arreglo[3] notas):flotante{
    entero suma = notas[0] + notas[1] + notas[2];
    flotante promedio = suma / 3;
    retornar promedio;
}

// Funcion para buscar en lista dinamica
funcion buscarEnLista(texto lista nombres, texto buscar):entero{
    para(entero i = 0; i < 5; i = i + 1){
        si (nombres[i] == buscar){
            retornar i;
        }
    }
    retornar -1;
}

// Funcion para mostrar menu principal
funcion mostrarMenu(){
    imprimir("=====================================");
    imprimir("  DEMO COMPLETA DE LYRA");
    imprimir("=====================================");
    imprimir("1. Demostrar Arreglos (Tamano Fijo)");
    imprimir("2. Demostrar Listas (Dinamicas)");
    imprimir("3. Demostrar Estructuras");
    imprimir("4. Operaciones Matematicas");
    imprimir("5. Operaciones Logicas");
    imprimir("6. Estructuras de Control");
    imprimir("0. Salir");
    imprimir("=====================================");
}

// Funcion para demostrar ARREGLOS (tamano fijo, acceso directo)
funcion demoArreglos(){
    imprimir("");
    imprimir("=== DEMO DE ARREGLOS ===");
    imprimir("Los arreglos tienen tamano fijo definido");
    imprimir("");
    
    // Arreglo de notas con tamano fijo de 3
    entero arreglo[3] notas = [85, 92, 78];
    imprimir("Arreglo de notas [3]:", notas[0], notas[1], notas[2]);
    
    // Modificar elemento especifico
    notas[1] = 95;
    imprimir("Modificando nota 2:", notas[1]);
    
    // Calcular promedio usando arreglo
    flotante prom = promedioArreglo(notas);
    imprimir("Promedio calculado:", prom);
    
    // Arreglo de precios
    flotante arreglo[4] precios = [19.99, 25.50, 10.00, 30.75];
    imprimir("");
    imprimir("Arreglo de precios [4]:");
    para(entero i = 0; i < 4; i = i + 1){
        imprimir("  Precio", i, ":", precios[i]);
    }
}

// Funcion para demostrar LISTAS (dinamicas, para colecciones)
funcion demoListas(){
    imprimir("");
    imprimir("=== DEMO DE LISTAS ===");
    imprimir("Las listas son dinamicas y flexibles");
    imprimir("");
    
    // Lista de nombres de ciudades
    texto lista ciudades = ["Madrid", "Barcelona", "Valencia", "Sevilla", "Bilbao"];
    imprimir("Lista de ciudades:");
    para(entero i = 0; i < 5; i = i + 1){
        imprimir("  ", i, ".", ciudades[i]);
    }
    
    // Modificar elemento en lista
    imprimir("");
    imprimir("Cambiando Barcelona por Zaragoza...");
    ciudades[1] = "Zaragoza";
    imprimir("Nueva lista:", ciudades[0], ciudades[1], ciudades[2]);
    
    // Buscar en lista
    imprimir("");
    texto buscar = "Valencia";
    entero pos = buscarEnLista(ciudades, buscar);
    si (pos >= 0){
        imprimir(buscar, "encontrada en posicion:", pos);
    }
    sino {
        imprimir(buscar, "no encontrada");
    }
    
    // Lista de estados booleanos
    booleano lista estados = [verdadero, falso, verdadero, verdadero, falso];
    imprimir("");
    imprimir("Lista de estados booleanos:");
    entero contador = 0;
    para(entero i = 0; i < 5; i = i + 1){
        si (estados[i]){
            contador = contador + 1;
        }
    }
    imprimir("Estados activos:", contador, "de 5");
}

// Funcion para demostrar ESTRUCTURAS
funcion demoEstructuras(){
    imprimir("");
    imprimir("=== DEMO DE ESTRUCTURAS ===");
    imprimir("Estructuras personalizadas con campos");
    imprimir("");
    
    // Crear productos
    Producto p1 = {nombre: "Laptop", precio: 899.99, stock: 15};
    Producto p2 = {nombre: "Mouse", precio: 25.50, stock: 50};
    Producto p3 = {nombre: "Teclado", precio: 45.00, stock: 30};
    
    imprimir("Inventario de productos:");
    imprimir("1.", p1.nombre, "- $", p1.precio, "- Stock:", p1.stock);
    imprimir("2.", p2.nombre, "- $", p2.precio, "- Stock:", p2.stock);
    imprimir("3.", p3.nombre, "- $", p3.precio, "- Stock:", p3.stock);
    
    // Calcular valor total
    flotante total = p1.precio + p2.precio + p3.precio;
    imprimir("");
    imprimir("Valor total del inventario: $", total);
    
    // Modificar stock
    imprimir("");
    imprimir("Vendiendo 5 laptops...");
    p1.stock = p1.stock - 5;
    imprimir("Stock actualizado:", p1.nombre, "-", p1.stock, "unidades");
    
    // Crear estudiantes
    imprimir("");
    imprimir("Registro de estudiantes:");
    Estudiante e1 = {nombre: "Ana", promedio: 92.5, estado: "Excelente"};
    Estudiante e2 = {nombre: "Carlos", promedio: 78.0, estado: "Bueno"};
    
    imprimir("-", e1.nombre, ":", e1.promedio, "-", e1.estado);
    imprimir("-", e2.nombre, ":", e2.promedio, "-", e2.estado);
}

// Funcion para operaciones matematicas
funcion demoMatematicas(){
    imprimir("");
    imprimir("=== OPERACIONES MATEMATICAS ===");
    
    entero a = 15;
    entero b = 4;
    flotante x = 10.5;
    flotante y = 3.2;
    
    imprimir("Enteros: a =", a, ", b =", b);
    imprimir("Suma:", a + b);
    imprimir("Resta:", a - b);
    imprimir("Multiplicacion:", a * b);
    imprimir("Division entera:", a / b);
    imprimir("Modulo:", a % b);
    
    imprimir("");
    imprimir("Flotantes: x =", x, ", y =", y);
    imprimir("Suma:", x + y);
    imprimir("Resta:", x - y);
    imprimir("Multiplicacion:", x * y);
    imprimir("Division:", x / y);
}

// Funcion para operaciones logicas
funcion demoLogica(){
    imprimir("");
    imprimir("=== OPERACIONES LOGICAS ===");
    
    booleano verdad = verdadero;
    booleano mentira = falso;
    
    imprimir("verdad = verdadero");
    imprimir("mentira = falso");
    imprimir("");
    
    imprimir("verdad yy mentira =", verdad yy mentira);
    imprimir("verdad oo mentira =", verdad oo mentira);
    imprimir("no verdad =", no verdad);
    imprimir("no mentira =", no mentira);
    
    imprimir("");
    imprimir("Comparaciones:");
    entero num1 = 10;
    entero num2 = 20;
    imprimir("num1 =", num1, ", num2 =", num2);
    imprimir("num1 == num2:", num1 == num2);
    imprimir("num1 != num2:", num1 != num2);
    imprimir("num1 < num2:", num1 < num2);
    imprimir("num1 > num2:", num1 > num2);
    imprimir("num1 <= num2:", num1 <= num2);
    imprimir("num1 >= num2:", num1 >= num2);
}

// Funcion para estructuras de control
funcion demoControl(){
    imprimir("");
    imprimir("=== ESTRUCTURAS DE CONTROL ===");
    
    // Condicional SI-SINOSI-SINO
    imprimir("");
    imprimir("1. Condicional (si-sinosi-sino):");
    entero edad = 20;
    si (edad < 18){
        imprimir("Menor de edad");
    }
    sinosi (edad >= 18 yy edad < 65){
        imprimir("Adulto - Edad:", edad);
    }
    sino {
        imprimir("Adulto mayor");
    }
    
    // Switch (cuando)
    imprimir("");
    imprimir("2. Switch (cuando):");
    entero dia = 3;
    texto nombreDia = "";
    cuando (dia){
        caso 1:
            nombreDia = "Lunes";
            terminar;
        caso 2:
            nombreDia = "Martes";
            terminar;
        caso 3:
            nombreDia = "Miercoles";
            terminar;
        defecto:
            nombreDia = "Otro dia";
            terminar;
    }
    imprimir("Dia", dia, "es:", nombreDia);
    
    // Ciclo MIENTRAS
    imprimir("");
    imprimir("3. Ciclo mientras:");
    entero contador = 1;
    mientras(contador <= 3){
        imprimir("  Iteracion:", contador);
        contador = contador + 1;
    }
    
    // Ciclo PARA
    imprimir("");
    imprimir("4. Ciclo para:");
    para(entero i = 1; i <= 3; i = i + 1){
        imprimir("  Ciclo", i);
    }
}

// Funcion principal
funcion principal(){
    imprimir("BIENVENIDO A LYRA");
    imprimir("Lenguaje de Programacion en Espanol");
    imprimir("");
    
    booleano continuar = verdadero;
    
    mientras(continuar){
        mostrarMenu();
        imprimir("");
        imprimir("Seleccione una opcion:");
        entero opcion = leer;
        
        cuando (opcion){
            caso 1:
                demoArreglos();
                terminar;
            caso 2:
                demoListas();
                terminar;
            caso 3:
                demoEstructuras();
                terminar;
            caso 4:
                demoMatematicas();
                terminar;
            caso 5:
                demoLogica();
                terminar;
            caso 6:
                demoControl();
                terminar;
            caso 0:
                imprimir("");
                imprimir("Gracias por usar Lyra!");
                imprimir("Hasta pronto!");
                continuar = falso;
                terminar;
            defecto:
                imprimir("");
                imprimir("Opcion invalida. Intente de nuevo.");
                terminar;
        }
        
        imprimir("");
        imprimir("Presione Enter para continuar...");
    }
    
    imprimir("");
    imprimir("=== FIN DEL PROGRAMA ===");
}
'''

code_area.insert("1.0", initial_code)
window.mainloop()