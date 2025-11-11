#!/usr/bin/env python3
"""
Test Runner para el compilador de lenguaje
Ejecuta todos los tests y documenta errores encontrados
"""

import os
import sys
import json
from io import StringIO
import compile as compile_module
import execute as execute_module

class MockTk:
    """Mock de tkinter para testing sin interfaz gráfica"""
    NORMAL = 'normal'
    DISABLED = 'disabled'
    END = 'end'
    INSERT = 'insert'

class MockOutput:
    """Mock del widget de output"""
    def __init__(self):
        self.content = []
        self.state_value = MockTk.NORMAL
        self.bindings = {}

    def config(self, state):
        self.state_value = state

    def delete(self, start, end):
        if start == "1.0" and end == MockTk.END:
            self.content = []

    def insert(self, position, text):
        self.content.append(text)

    def get(self, start, end):
        return ''.join(self.content)

    def see(self, position):
        pass

    def update(self):
        pass

    def get_text(self):
        return ''.join(self.content)

    def bind(self, event, handler):
        """Mock bind method"""
        self.bindings[event] = handler

    def unbind(self, event):
        """Mock unbind method"""
        if event in self.bindings:
            del self.bindings[event]

    def index(self, position):
        """Mock index method"""
        return "1.0"

    def mark_set(self, mark, position):
        """Mock mark_set method"""
        pass

    def compare(self, pos1, op, pos2):
        """Mock compare method"""
        return False

    def focus_set(self):
        """Mock focus_set method"""
        pass

    def mainloop(self):
        """Mock mainloop method - do nothing in tests"""
        pass

    def quit(self):
        """Mock quit method"""
        pass

    def after(self, delay, callback):
        """Mock after method"""
        pass

class MockCodeArea:
    """Mock del área de código"""
    def __init__(self, code):
        self.code = code

    def get(self, start, end):
        return self.code

def run_test(test_file):
    """
    Ejecuta un test individual
    Retorna: (success, output, error)
    """
    test_name = os.path.basename(test_file)

    try:
        # Leer el código del test
        with open(test_file, 'r', encoding='utf-8') as f:
            code = f.read()

        # Resetear estado del compilador
        compile_module.compiled_functions = []
        execute_module.global_variables = {}

        # Crear mocks
        tk = MockTk()
        compile_output = MockOutput()
        execute_output = MockOutput()
        code_area = MockCodeArea(code)

        # Compilar
        compile_module.compileCode(compile_output, code_area, tk)
        compile_result = compile_output.get_text()

        # Verificar si hubo errores de compilación
        if "Error:" in compile_result or "error:" in compile_result.lower():
            return {
                'test': test_name,
                'status': 'compilation_error',
                'compilation_output': compile_result,
                'execution_output': None,
                'error': None
            }

        # Si compiló correctamente, intentar ejecutar
        if "Compilación exitosa" in compile_result:
            try:
                # Mock de user input que retorna valores por defecto
                original_get_input = execute_module.get_user_input
                execute_module.get_user_input = lambda output, tk: "0"

                execute_module.executeCode(execute_output, code_area, tk)
                execution_result = execute_output.get_text()

                # Restaurar función original
                execute_module.get_user_input = original_get_input

                # Verificar si hubo errores de ejecución
                if "Error de ejecución:" in execution_result or "Error:" in execution_result:
                    return {
                        'test': test_name,
                        'status': 'runtime_error',
                        'compilation_output': compile_result,
                        'execution_output': execution_result,
                        'error': None
                    }
                else:
                    return {
                        'test': test_name,
                        'status': 'success',
                        'compilation_output': compile_result,
                        'execution_output': execution_result,
                        'error': None
                    }
            except Exception as e:
                return {
                    'test': test_name,
                    'status': 'runtime_exception',
                    'compilation_output': compile_result,
                    'execution_output': execute_output.get_text(),
                    'error': str(e)
                }
        else:
            return {
                'test': test_name,
                'status': 'compilation_failed',
                'compilation_output': compile_result,
                'execution_output': None,
                'error': None
            }

    except Exception as e:
        return {
            'test': test_name,
            'status': 'exception',
            'compilation_output': None,
            'execution_output': None,
            'error': str(e)
        }

def main():
    """Ejecuta todos los tests y genera reporte"""
    tests_dir = '/home/user/Programming-Lenguaje-Test/tests'

    # Encontrar todos los archivos de test
    test_files = []
    for file in os.listdir(tests_dir):
        if file.startswith('test_') and file.endswith('.txt'):
            test_files.append(os.path.join(tests_dir, file))

    test_files.sort()

    print(f"Ejecutando {len(test_files)} tests...\n")
    print("=" * 80)

    results = []

    for test_file in test_files:
        print(f"\nEjecutando: {os.path.basename(test_file)}")
        result = run_test(test_file)
        results.append(result)

        # Imprimir resultado resumido
        status_symbols = {
            'success': '✓',
            'compilation_error': '✗ (Compilation Error)',
            'runtime_error': '✗ (Runtime Error)',
            'runtime_exception': '✗ (Exception)',
            'compilation_failed': '✗ (Compilation Failed)',
            'exception': '✗ (Exception)'
        }

        print(f"  Estado: {status_symbols.get(result['status'], '?')}")

        if result['error']:
            print(f"  Error: {result['error']}")

    print("\n" + "=" * 80)
    print("\n=== RESUMEN DE RESULTADOS ===\n")

    # Contar resultados por tipo
    status_counts = {}
    for result in results:
        status = result['status']
        status_counts[status] = status_counts.get(status, 0) + 1

    print(f"Total de tests: {len(results)}")
    for status, count in sorted(status_counts.items()):
        print(f"  {status}: {count}")

    # Guardar resultados detallados en JSON
    output_file = '/home/user/Programming-Lenguaje-Test/tests/test_results.json'
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(results, f, indent=2, ensure_ascii=False)

    print(f"\nResultados detallados guardados en: {output_file}")

    # Generar reporte de errores
    generate_error_report(results)

    return results

def generate_error_report(results):
    """Genera un reporte detallado de errores encontrados"""
    report_file = '/home/user/Programming-Lenguaje-Test/tests/ERROR_REPORT.md'

    with open(report_file, 'w', encoding='utf-8') as f:
        f.write("# Reporte de Errores - Suite de Tests del Compilador\n\n")
        f.write(f"**Total de tests ejecutados:** {len(results)}\n\n")

        # Tests exitosos
        successful = [r for r in results if r['status'] == 'success']
        f.write(f"## Tests Exitosos ({len(successful)})\n\n")
        for result in successful:
            f.write(f"- ✓ {result['test']}\n")

        f.write("\n---\n\n")

        # Errores de compilación
        compilation_errors = [r for r in results if 'compilation' in r['status'] and r['status'] != 'success']
        f.write(f"## Errores de Compilación ({len(compilation_errors)})\n\n")
        for result in compilation_errors:
            f.write(f"### {result['test']}\n\n")
            f.write("**Salida de compilación:**\n```\n")
            f.write(result['compilation_output'] or 'N/A')
            f.write("\n```\n\n")

        # Errores de ejecución
        runtime_errors = [r for r in results if 'runtime' in r['status']]
        f.write(f"## Errores de Ejecución ({len(runtime_errors)})\n\n")
        for result in runtime_errors:
            f.write(f"### {result['test']}\n\n")
            f.write("**Salida de ejecución:**\n```\n")
            f.write(result['execution_output'] or 'N/A')
            f.write("\n```\n\n")
            if result['error']:
                f.write(f"**Excepción:** `{result['error']}`\n\n")

        # Excepciones
        exceptions = [r for r in results if r['status'] == 'exception']
        f.write(f"## Excepciones no Controladas ({len(exceptions)})\n\n")
        for result in exceptions:
            f.write(f"### {result['test']}\n\n")
            f.write(f"**Error:** `{result['error']}`\n\n")

    print(f"Reporte de errores guardado en: {report_file}")

if __name__ == '__main__':
    main()
