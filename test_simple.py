import tkinter as tk
from tkinter import scrolledtext
from compile import compileCode

# Crear ventana simple para pruebas
window = tk.Tk()
window.withdraw()  # Ocultar la ventana

# Crear widgets necesarios
code_area = tk.Text(window)
output = tk.Text(window)

# Código de prueba simple
test_code = '''
funcion principal(){
    entero arreglo[2] notas = [10, 20];
    entero suma = notas[0]+notas[1];
    imprimir("Suma:", suma);
}
'''

code_area.insert("1.0", test_code)

# Intentar compilar
try:
    compileCode(output, code_area, tk)
    print("Compilación exitosa!")
    print("\nOutput:")
    print(output.get("1.0", tk.END))
except Exception as e:
    print(f"Error en compilación: {e}")
    import traceback
    traceback.print_exc()

window.quit()
