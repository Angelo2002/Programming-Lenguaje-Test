import tkinter as tk
from tkinter import scrolledtext, ttk

from compile import compileCode
from execute import executeCode

def insert_code(code):
    position = code_area.index(tk.INSERT)
    code_area.insert(position, code)

def show_options():
    options = tk.Toplevel(window)
    options.title("Opciones - Estructuras del Lenguaje")
    options.geometry("700x520")

    # Notebook con pestañas principales
    nb = ttk.Notebook(options)
    nb.pack(fill=tk.BOTH, expand=True)

    def make_scrollable_tab(title):
        frame = tk.Frame(nb)
        nb.add(frame, text=title)
        canvas = tk.Canvas(frame)
        scrollbar = tk.Scrollbar(frame, orient="vertical", command=canvas.yview)
        inner = tk.Frame(canvas)
        inner.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
        canvas.create_window((0, 0), window=inner, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        return inner

    def add_example(parent, title, code, note=None):
        tk.Label(parent, text=title, font=("Arial", 10, "bold")).pack(anchor='w', padx=8, pady=(8,0))
        if note:
            tk.Label(parent, text=note, wraplength=520, justify='left').pack(anchor='w', padx=8)
        btn = tk.Button(parent, text="Insertar ejemplo", command=lambda c=code: insert_code(c))
        btn.pack(anchor='w', padx=8, pady=4)
        # small preview
        preview = tk.Label(parent, text=(code if len(code) < 200 else code[:200] + "..."), justify='left', fg='gray')
        preview.pack(fill='x', padx=8)

    # Palabras reservadas
    tab_palabras = make_scrollable_tab("Palabras reservadas")
    tk.Label(tab_palabras, text="Lista de palabras reservadas y su uso.", font=("Arial", 11)).pack(anchor='w', padx=8, pady=6)
    palabras = {
        "si/sino": "si (condicion) {\n    // ...\n}\nsino {\n    // ...\n}\n",
        "mientras": "mientras(condicion) {\n    // ...\n}\n",
        "para": "para(entero i = 0; i < n; i = i + 1) {\n    // ...\n}\n",
        "funcion": "funcion nombre(parametros){\n    // ...\n}\n",
        "estructura": "estructura Nombre {\n    // campos\n}\n",
        "imprimir/leer": "imprimir(\"texto\");\ntexto x = leer;\n",
        "retornar": "retornar valor;\n",
        "booleano (verdadero/falso)": "booleano flag = verdadero;\n"
    }
    for k, v in palabras.items():
        add_example(tab_palabras, k, v)

    # Sintaxis (subpestañas)
    tab_sintaxis_parent = tk.Frame(nb)
    nb.add(tab_sintaxis_parent, text="Sintaxis")
    sub_nb = ttk.Notebook(tab_sintaxis_parent)
    sub_nb.pack(fill=tk.BOTH, expand=True)

    # --- Control sub-tab ---
    sc_frame = tk.Frame(sub_nb)
    sub_nb.add(sc_frame, text="Control")
    sc_canvas = tk.Canvas(sc_frame)
    sc_scroll = tk.Scrollbar(sc_frame, orient="vertical", command=sc_canvas.yview)
    sc_inner = tk.Frame(sc_canvas)
    sc_inner.bind("<Configure>", lambda e: sc_canvas.configure(scrollregion=sc_canvas.bbox("all")))
    sc_canvas.create_window((0,0), window=sc_inner, anchor='nw')
    sc_canvas.configure(yscrollcommand=sc_scroll.set)
    sc_canvas.pack(side='left', fill='both', expand=True)
    sc_scroll.pack(side='right', fill='y')

    add_example(sc_inner, "Condicionales (si / sinosi / sino)",
                "si (valor == 1 ){\n    // instrucción\n}\nsinosi (valor == 2 ){\n    // instrucción\n}\nsino {\n    // instrucción\n}\n",
                "Estructuras condicionales simples y encadenadas.")

    add_example(sc_inner, "Switch (cuando / caso / terminar)",
                "cuando (valor) {\n    caso 1:\n        // valor == 1\n        terminar;\n    caso 2:\n        // valor == 2\n        terminar;\n    defecto:\n        // otro\n        terminar;\n}\n",
                "Selección múltiple con casos y 'terminar' para romper el flujo.")

    add_example(sc_inner, "Ciclos (para / mientras)",
                "para(entero i = 0; i < 10; i = i + 1){\n    // iteración\n}\n\nmientras(condicion){\n    // repetir mientras\n}\n",
                "Estructuras de bucle for y while.")

    # --- Funciones sub-tab ---
    sf_frame = tk.Frame(sub_nb)
    sub_nb.add(sf_frame, text="Funciones")
    sf_canvas = tk.Canvas(sf_frame)
    sf_scroll = tk.Scrollbar(sf_frame, orient="vertical", command=sf_canvas.yview)
    sf_inner = tk.Frame(sf_canvas)
    sf_inner.bind("<Configure>", lambda e: sf_canvas.configure(scrollregion=sf_canvas.bbox("all")))
    sf_canvas.create_window((0,0), window=sf_inner, anchor='nw')
    sf_canvas.configure(yscrollcommand=sf_scroll.set)
    sf_canvas.pack(side='left', fill='both', expand=True)
    sf_scroll.pack(side='right', fill='y')

    add_example(sf_inner, "Funcion que retorna valor",
                "funcion nombre (TIPO parametro1, TIPO parametro2):TIPO {\n    retornar x;\n}\n",
                "Definición de función con tipo de retorno.")

    add_example(sf_inner, "Funcion vacía (sin retorno)",
                "funcion nombre (TIPO parametro1, TIPO parametro2) {\n    // cuerpo\n}\n",
                "Función sin valor de retorno.")

    # --- Operaciones sub-tab ---
    so_frame = tk.Frame(sub_nb)
    sub_nb.add(so_frame, text="Operaciones")
    so_canvas = tk.Canvas(so_frame)
    so_scroll = tk.Scrollbar(so_frame, orient="vertical", command=so_canvas.yview)
    so_inner = tk.Frame(so_canvas)
    so_inner.bind("<Configure>", lambda e: so_canvas.configure(scrollregion=so_canvas.bbox("all")))
    so_canvas.create_window((0,0), window=so_inner, anchor='nw')
    so_canvas.configure(yscrollcommand=so_scroll.set)
    so_canvas.pack(side='left', fill='both', expand=True)
    so_scroll.pack(side='right', fill='y')

    add_example(so_inner, "Aritméticas",
                "// Aritméticas: + - * /\nentero a = 10;\nentero b = 3;\nimprimir(a + b);\nimprimir(a - b);\nimprimir(a * b);\nimprimir(a / b);\n",
                "Suma, resta, multiplicación y división.")

    add_example(so_inner, "Lógicas",
                "// Lógicas: yy (and), oo (or), no (not)\nbooleano x = verdadero;\nbooleano y = falso;\nimprimir(x yy y);\nimprimir(x oo y);\nimprimir(no x);\n",
                "Operadores booleanos y comparaciones (==, !=, =). Note: assignment usa '='.")

    add_example(so_inner, "Comparaciones y asignación",
                "a == b    // igual\na != b    // diferente\na = b     // asignar\n",
                "Comparadores y asignación.")

    # Entrada / Salida
    add_example(so_inner, "Entrada y salida",
                "imprimir(\"Ingrese su nombre:\");\ntexto nombre = leer;\nimprimir(\"Hola, \", nombre);\n",
                "Ejemplo básico de leer y escribir variables.")

    # Semántica
    tab_semantica = make_scrollable_tab("Semántica")
    tk.Label(tab_semantica, text="Semántica: reglas y convenciones del lenguaje.", font=("Arial", 11)).pack(anchor='w', padx=8, pady=6)
    sem_text = (
        "Este lenguaje usa una función principal opcional llamada 'principal' que controla el flujo del programa.\n"
        "Las reglas de semántica incluyen: tipos estáticos por declaración, alcance local dentro de funciones,\n"
        "y retorno de valores por medio de 'retornar'. La indentación mejora la legibilidad, pero no es\n"
        "forzosamente significativa para el parser (depende de la implementación). Los identificadores deben\n"
        "declararse antes de usarse.\n"
    )
    tk.Label(tab_semantica, text=sem_text, wraplength=640, justify='left').pack(anchor='w', padx=8)
    add_example(tab_semantica, "Ejemplo: alcance y retorno",
                "funcion ejemplo(){\n    entero x = 10; // variable local declarada dentro de la función\n    entero y = 5;\n    retornar x + y;\n}\n",
                "Muestra declaración de variables dentro de funciones y uso de 'retornar'.")

    # Tipos de datos
    tab_tipos = make_scrollable_tab("Tipos de datos")
    tk.Label(tab_tipos, text="Tipos de datos: simples y compuestos.", font=("Arial", 11)).pack(anchor='w', padx=8, pady=6)
    tipos = {
        "Entero": "entero edad = 30;\n",
        "Flotante": "flotante precio = 19.99;\n",
        "Texto": "texto nombre = \"Hola Mundo\";\n",
        "Caracter": "caracter letra = 'a';\n",
        "Booleano": "booleano activo = verdadero;\n",
        "Nulo": "texto nada = nulo; // representa ausencia de valor\n",
        "Arreglo (compuesto)": "entero arreglo[3] nums = [1,2,3];\n",
        "Lista (compuesto)": "texto lista palabras = [\"uno\", \"dos\"];\n"
    }
    for k, v in tipos.items():
        add_example(tab_tipos, k, v)

    # Funcion principal: pestaña dedicada para insertar la función principal completa
    tab_principal = make_scrollable_tab("Función principal")
    principal_code = '''funcion principal(){
    imprimir("BIENVENIDO A LYRA");
    imprimir("Lenguaje de Programacion en Espanol");
}'''
    add_example(tab_principal, "Funcion principal (completa)", principal_code, "Inserta la función principal completa en el editor.")

    # Small helper: focus options window when opened
    options.transient(window)
    options.grab_set()

# Main window
window = tk.Tk()
window.title("Code Editor")
window.geometry("1200x700")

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
code_area = scrolledtext.ScrolledText(left_frame, width=90, height=20, font=("Courier", 10))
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