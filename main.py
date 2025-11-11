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

# Initial code — Demo that exercises all documented features
initial_code = '''// DEMO PRACTICO DE LYRA - Usa las secciones del menu de Opciones
// Incluye: Tipos, Operaciones, Funciones, Control, E/S, Arreglos, Listas y Estructuras

// Estructuras
estructura Producto {
    texto nombre;
    flotante precio;
    entero stock
}

// FUNCIONES DE UTILIDAD
funcion suma(entero a, entero b):entero{
    retornar a + b;
}

funcion saludar(texto nombre){
    imprimir("Hola, ", nombre);
}

// DEMOS POR TEMAS
funcion demoTipos(){
    // Tipos simples
    entero edad = 28;
    flotante peso = 72.5;
    texto nombre = "Ana"; // string / texto
    caracter inicial = 'A';
    booleano activo = verdadero;
    texto nada = nulo; // ausencia de valor

    imprimir("Tipos: edad=", edad, ", peso=", peso, ", nombre=", nombre, ", inicial=", inicial, ", activo=", activo);
}

funcion demoCompuestos(){
    // Arreglo (tamano fijo)
    entero arreglo[3] nums = [2, 4, 6];
    imprimir("Arreglo nums:", nums[0], nums[1], nums[2]);

    // Lista (dinamica)
    texto lista palabras = ["uno", "dos", "tres"];
    imprimir("Lista palabras:", palabras[0], palabras[1], palabras[2]);
}

funcion demoOperaciones(){
    entero a = 7;
    entero b = 3;
    imprimir("Aritmetica: a=", a, " b=", b);
    imprimir("suma=", a + b, " resta=", a - b, " mult=", a * b, " div=", a / b);

    booleano x = verdadero;
    booleano y = falso;
    imprimir("Logica: x yy y =", x yy y, " x oo y =", x oo y, " no x =", no x);
}

funcion demoControl(){
    entero n = 2;
    si (n == 1){
        imprimir("n es 1");
    }
    sinosi (n == 2){
        imprimir("n es 2");
    }
    sino {
        imprimir("n no es 1 ni 2");
    }

    entero i = 0;
    mientras(i < 3){
        imprimir("mientras i=", i);
        i = i + 1;
    }

    para(entero j = 0; j < 3; j = j + 1){
        imprimir("para j=", j);
    }

    entero dia = 2;
    texto nombreDia = "";
    cuando (dia){
        caso 1:
            nombreDia = "Lunes";
            terminar;
        caso 2:
            nombreDia = "Martes";
            terminar;
        defecto:
            nombreDia = "Otro dia";
            terminar;
    }
    imprimir("Dia ", dia, " => ", nombreDia);
    
    // Switch con texto
    texto comando = "inicio";
    texto respuesta = "";
    cuando (comando){
        caso "inicio":
            respuesta = "Iniciando sistema...";
            terminar;
        caso "parar":
            respuesta = "Deteniendo...";
            terminar;
        caso "ayuda":
            respuesta = "Mostrando ayuda";
            terminar;
        defecto:
            respuesta = "Comando desconocido";
            terminar;
    }
    imprimir("Comando '", comando, "' => ", respuesta);
}

funcion demoEntradaSalida(){
    imprimir("(Demo) Ingrese su nombre: ");
    texto usuario = leer; // en tiempo real pedira entrada al ejecutar
    imprimir("Hola ", usuario, ", esto es una demostracion de leer/escribir.");
}

// Funcion principal que pone todo en practica
funcion principal(){
    imprimir("=== DEMO COMPLETO: ESTRUCTURAS DEL LENGUAJE ===");
    imprimir("");

    demoTipos();
    demoCompuestos();
    demoOperaciones();
    demoControl();

    //Ejemplo de uso de estructuras y funciones
    Producto p = {nombre: "Teclado", precio: 45.0, stock: 10};
    imprimir("Producto:", p.nombre, "precio:", p.precio, "stock:", p.stock);

    entero resultado = suma(5, 8);
    imprimir("suma(5,8)=", resultado);

    saludar("Mundo");

    demoEntradaSalida();

    imprimir("");
    imprimir("=== FIN DEL DEMO ===");
}
'''

code_area.insert("1.0", initial_code)
window.mainloop()