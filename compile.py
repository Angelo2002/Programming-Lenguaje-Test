
from compiler.functions import analyze_functions
from user_input import get_user_input

# Variable global para almacenar las funciones compiladas
compiled_functions = []

def fillTypeTable():
    return [
        ["funcion","si","sino","sinosi","cuando","para","mientras","imprimir","leer","retornar","estructura"],
        [],
        ["entero","flotante","booleano","caracter","texto","arreglo","lista"],
        []  # [3] Estructuras personalizadas definidas por el usuario
    ]

def remove_comments(code):
    """Elimina comentarios // del código"""
    lines = code.split('\n')
    cleaned_lines = []
    
    for line in lines:
        # Buscar // pero respetando strings
        in_string = False
        string_char = None
        comment_pos = -1
        
        for i, char in enumerate(line):
            if char in ['"', "'"] and (i == 0 or line[i-1] != '\\'):
                if not in_string:
                    in_string = True
                    string_char = char
                elif char == string_char:
                    in_string = False
                    string_char = None
            elif not in_string and i < len(line) - 1 and line[i:i+2] == '//':
                comment_pos = i
                break
        
        if comment_pos != -1:
            cleaned_lines.append(line[:comment_pos])
        else:
            cleaned_lines.append(line)
    
    return '\n'.join(cleaned_lines)

def parse_structures(content, type_table, output, tk):
    """Parsea las declaraciones de estructuras y las agrega a la tabla de tipos"""
    import re
    
    # Buscar todas las declaraciones de estructuras: estructura NombreStruct { ... }
    pattern = r'estructura\s+(\w+)\s*\{([^}]*)\}'
    matches = re.finditer(pattern, content)
    
    for match in matches:
        struct_name = match.group(1)
        struct_body = match.group(2).strip()
        
        # Validar que el nombre no sea palabra reservada
        if struct_name in type_table[0]:
            output.insert(tk.END, f"Error: '{struct_name}' es una palabra reservada.\n")
            return None
        
        # Validar que no esté ya definida
        for existing in type_table[3]:
            if existing['name'] == struct_name:
                output.insert(tk.END, f"Error: La estructura '{struct_name}' ya está definida.\n")
                return None
        
        # Parsear los campos de la estructura
        fields = []
        lines = struct_body.split(';')
        for line in lines:
            line = line.strip()
            if not line:
                continue
            
            parts = line.split()
            if len(parts) != 2:
                output.insert(tk.END, f"Error: Campo mal definido en estructura '{struct_name}': {line}\n")
                return None
            
            field_type = parts[0]
            field_name = parts[1]
            
            # Validar que el tipo sea válido
            if field_type not in type_table[2] and field_type not in [s['name'] for s in type_table[3]]:
                output.insert(tk.END, f"Error: Tipo '{field_type}' no reconocido en estructura '{struct_name}'.\n")
                return None
            
            fields.append({'type': field_type, 'name': field_name})
        
        # Agregar la estructura a la tabla de tipos
        type_table[3].append({
            'name': struct_name,
            'fields': fields
        })
        
        # También agregar el nombre a los tipos básicos para que pueda ser usado
        type_table[2].append(struct_name)
    
    return type_table[3]

def smart_divide_function_content(function_content, internal_braces):
    """
    Divide el contenido de una función respetando paréntesis y llaves.
    Los punto y coma dentro de paréntesis no se consideran como delimitadores.
    """
    divided_content = []
    current_piece = ""
    paren_depth = 0
    brace_depth = 0
    in_quotes = False
    quote_char = None
    i = 0
    
    while i < len(function_content):
        char = function_content[i]
        
        # Manejo de comillas
        if char in ['"', "'"] and (i == 0 or function_content[i-1] != '\\'):
            if not in_quotes:
                in_quotes = True
                quote_char = char
            elif char == quote_char:
                in_quotes = False
                quote_char = None
        
        # Solo contar paréntesis y llaves fuera de comillas
        if not in_quotes:
            if char == '(':
                paren_depth += 1
            elif char == ')':
                paren_depth -= 1
            elif char == '{':
                brace_depth += 1
            elif char == '}':
                brace_depth -= 1
                current_piece += char
                # Si llegamos al nivel 0 de llaves, es el final de una estructura
                if brace_depth == 0:
                    divided_content.append(current_piece.strip())
                    current_piece = ""
                    i += 1
                    continue
            elif char == ';' and paren_depth == 0 and brace_depth == 0:
                # Solo dividir por ; si estamos fuera de paréntesis y llaves
                if current_piece.strip():
                    divided_content.append(current_piece.strip())
                    current_piece = ""
                i += 1
                continue
        
        current_piece += char
        i += 1
    
    # Agregar cualquier contenido restante
    if current_piece.strip():
        divided_content.append(current_piece.strip())
    
    return divided_content

def compileCode(output, code_area, tk):
    type_table = fillTypeTable()
    # 1 Revisar elementos grandes 
        # Funciones 
            # reconocer funciones (Palabra reservada y nombre)
            # verificar parametros (Tipo y nombre)
            # verificar contenido entre {}
    # 2 revisar que exista la funcion principal
    # 3 listar funciones (tipo, nombre, parametros[nombre,tipo], contenido)

    code = code_area.get("1.0", tk.END)
    
    # PASO 0: Eliminar comentarios
    code = remove_comments(code)
    
    # Habilitar edición temporalmente para limpiar y escribir
    output.config(state=tk.NORMAL)
    output.delete("1.0", tk.END) # Limpiar el output
    #output.insert(tk.END, f"Compiling...\n{code}\n")
    #output.insert(tk.END, "Compilation complete. Testing enable_input...")
    
    #analysis = analyze_functions(code)
    #print(analysis)
    
    # PASO 1: Procesar declaraciones de estructuras PRIMERO y removerlas del código
    structure_definitions = parse_structures(code, type_table, output, tk)
    if structure_definitions is None:
        return  # Hubo un error
    
    # PASO 2: Remover las definiciones de estructuras del código para que no interfieran
    import re
    content = code
    pattern = r'estructura\s+\w+\s*\{[^}]*\}'
    content = re.sub(pattern, '', content)
    
    open_braces = content.count('{')
    close_braces = content.count('}')
    if open_braces != close_braces:
        output.insert(tk.END, f"Error: Llaves desbalanceadas. '{{':, '}}':\n")
        return 
    lines = content.split('\n')
    numberLine = 1
    
    _pos_last_open_brace = 0
    _pos_last_close_brace = 0
    _pos_end_last_function = 0
    _inside_function = False

    # Recorrer un string char por char con indice
    #for idx, char in enumerate(content):

    _stack_open_braces_2 = []
    _not_function_braces_2 = []
    _function_braces_2 = []

    for line in lines:
        words = line.split(' ')
        for word in words:
            if(word != ' ') and (len(word)>0):
                #print(str(numberLine) + "[" + word + "]"+ str(len(word)))
                if(word == "funcion") and not _inside_function:
                    _inside_function = True
                    _pos_word = content.find(word, _pos_end_last_function)
                    _pos_close_brace = content.find('}', _pos_word) 
                    _pos_end_last_function = _pos_close_brace
                elif not _inside_function:
                    if(word == "funcion"):
                        output.insert(tk.END, f"Error: Linea '{numberLine}' No se permite declarar funciones dentro de otras funciones. \n")
                    else:
                        output.insert(tk.END, f"Error: Linea '{numberLine}' Todo debe estar contenido en funciones. \n")
                    return
                elif(word.find('{') != -1):
                    _pos_open_brace = content.find('{', _pos_last_open_brace)
                    _pos_last_open_brace = _pos_open_brace+1
                    _stack_open_braces_2.append(_pos_open_brace)
                elif(word.find('}') != -1):
                    _pos_close_brace = content.find('}', _pos_last_close_brace)
                    _pos_last_close_brace = _pos_close_brace+1
                    if(len(_stack_open_braces_2)==1):
                        auxtemp = int(_stack_open_braces_2.pop())
                        _function_braces_2.append([content[_pos_word:auxtemp],'',[],auxtemp,_pos_close_brace,[],[]])
                        _inside_function = False
                    else:
                        _not_function_braces_2.append([int(_stack_open_braces_2.pop()),_pos_close_brace])
        numberLine = numberLine + 1
    if _inside_function:
        output.insert(tk.END, f"Error:Todas las funciones deben tener llaves. \n")
        return

    output.insert(tk.END, f"Compiling...\n")
    for element in _function_braces_2:
        # 
        _first_space_header = element[0].find(' ')
        if(_first_space_header == -1):
            output.insert(tk.END, f"Error: Separe el nombre de la funcion con un espacio despues de la palabra funcion. \n")
            return
        _before_parameters_ = (element[0])[0:element[0].find('(')]
        _words_before_parameters = [w for w in _before_parameters_.split(' ') if w.strip()]

        #Revizar que _words_before_parameters_ solo sea funcion y nombre
        if(len(_words_before_parameters)!=2):
            output.insert(tk.END, f"Error: La función unicamente debe tener tipo y nombre antes de los parentesis ( ). \n")
            return
        else:#Revizar que nombre sea valido
            if(_words_before_parameters[0]!="funcion"):
                output.insert(tk.END, f"Error: La función debe ser definida con la palabra funcion. \n")
                return
            elif(not validMethodName(_words_before_parameters[1],type_table, output, tk)):
                output.insert(tk.END, f"Error: Nombre de funcion invalida. \n")
                return
            else:
                element[1] = _words_before_parameters[1]
                type_table[1].append([_words_before_parameters[1],[]])
        #Revizar y guardar tipo de la funcion
        _doublepoints = element[0].find(':')
        if _doublepoints != -1:
            # Extraer tipo de retorno y eliminar espacios en blanco
            return_type = (element[0])[_doublepoints+1:len(element[0])].strip()
            if validMethodType(return_type, type_table):
                element[5] = return_type
            else:
                output.insert(tk.END, f"Error: Funcion '{element[1]}' tipo de funcion incorrecto: '{return_type}'. \n")
                return
        else:
            element[5]=''
        #Obtener los parametros ()
        if (not (element[0].count('(')==1) or not (element[0].count(')')==1)):
            output.insert(tk.END, f"Error: Funcion '{element[1]}' con parentesis mal usados. \n")
            return
        _open_parenthesis = element[0].find('(')
        _close_parenthesis = element[0].find(')')
        _parentheses_content = (element[0])[_open_parenthesis+1:_close_parenthesis]
        # Revizar si tiene parametros
        if _parentheses_content.strip():
            #Revizar si tiene multiples parametros
            if(not _parentheses_content.find(',')== -1):
                _divided_parameters= _parentheses_content.split(',')
            else:
                _divided_parameters = [_parentheses_content]
            #Revizar que los parametros sean [Tipo, Nombre]
            for parameter in _divided_parameters:
                divided_parameter = [p for p in parameter.split(' ') if p.strip()]
                
                # Verificar si es un arreglo: tipo arreglo[tamaño] nombre (3 palabras)
                if len(divided_parameter) >= 3 and divided_parameter[1].startswith('arreglo['):
                    # Validar tipo base del arreglo
                    if divided_parameter[0] not in type_table[2]:
                        output.insert(tk.END, f"Error: Funcion '{element[1]}'. Tipo base '{divided_parameter[0]}' del arreglo no valido. \n")
                        return
                    # Validar nombre del parámetro
                    param_name = divided_parameter[2]
                    for existing_parameter in element[2]:
                        if(existing_parameter[1] == param_name):
                            output.insert(tk.END, f"Error: Funcion '{element[1]}'. Nombre de parametro '{param_name}' repetido. \n")
                            return
                    # Agregar parámetro: [tipo completo, nombre]
                    element[2].append([divided_parameter[0] + ' ' + divided_parameter[1], param_name])
                    continue
                
                # Verificar si es una lista: tipo lista nombre (3 palabras)
                if len(divided_parameter) >= 3 and divided_parameter[1] == 'lista':
                    # Validar tipo base de la lista
                    if divided_parameter[0] not in type_table[2]:
                        output.insert(tk.END, f"Error: Funcion '{element[1]}'. Tipo base '{divided_parameter[0]}' de la lista no valido. \n")
                        return
                    # Validar nombre del parámetro
                    param_name = divided_parameter[2]
                    for existing_parameter in element[2]:
                        if(existing_parameter[1] == param_name):
                            output.insert(tk.END, f"Error: Funcion '{element[1]}'. Nombre de parametro '{param_name}' repetido. \n")
                            return
                    # Agregar parámetro: [tipo completo, nombre]
                    element[2].append([divided_parameter[0] + ' lista', param_name])
                    continue
                
                # Parámetros normales: tipo nombre (2 palabras)
                if(not len(divided_parameter) == 2):
                    output.insert(tk.END, f"Error: Funcion '{element[1]}'. Los parametros deben ser [<tipo> <identificador>] o [<tipo> arreglo[tamaño] <identificador>] o [<tipo> lista <identificador>]. \n")
                    return
                #Revizar que el tipo sea valido
                if divided_parameter[0] not in type_table[2]:
                    # Verificar si es una estructura personalizada
                    is_valid_struct = False
                    for struct in type_table[3]:
                        if struct['name'] == divided_parameter[0]:
                            is_valid_struct = True
                            break
                    if not is_valid_struct:
                        output.insert(tk.END, f"Error: Funcion '{element[1]}'. Tipo '{divided_parameter[0]}' de los parametros no valido. \n")
                        return
                #Revizar que el nombre del parametro este disponible
                for existing_parameter in element[2]:
                    if(existing_parameter[1] == divided_parameter[1]):
                        output.insert(tk.END, f"Error: Funcion '{element[1]}'. Nombre de parametro '{existing_parameter[1]}' repetido. \n")
                        return
                #Si cumple todo se agrega a la lista de parametros
                element[2].append([divided_parameter[0],divided_parameter[1]])
        # Dividir contenido por limitadores (respetando paréntesis y llaves)
        function_content = content[element[3]+1:element[4]]
        divided_function_content = []
        _internal_not_function_braces =[]
        findBraces(_internal_not_function_braces, function_content)
        
        # Nueva lógica de división que respeta paréntesis
        divided_function_content = smart_divide_function_content(function_content, _internal_not_function_braces)
        parse_function_content(divided_function_content,element, type_table)
        
        #element[6].append(divided_function_content)
        #Dividir el contenido de la función según estructuras [si, cuando, for, while, sino, etc...] usando ; y {}
        # Identificando las distintas partes dentro de una funcion
        #Revizar que exista la función principal
        #Iniciar a hacer las cosas según las estructuras en el orden dentro de principal
        print(" funcion braces 2 ",element)
    
    # Verificar que existe la función principal
    has_principal = False
    principal_func = None
    for func in _function_braces_2:
        if func[1] == "principal":
            has_principal = True
            principal_func = func
            break
    
    if not has_principal:
        output.insert(tk.END, f"Error: No se encontró la función 'principal'. Todo programa debe tener una función principal.\n")
        return
    
    output.insert(tk.END, f"Compilación exitosa.\n")
    output.insert(tk.END, f"Funciones encontradas: {len(_function_braces_2)}\n")
    for func in _function_braces_2:
        output.insert(tk.END, f"  - {func[1]} ({len(func[2])} parámetros, {len(func[6])} instrucciones)\n")
    
    # Guardar las funciones compiladas para ejecución
    global compiled_functions
    compiled_functions = _function_braces_2
    
    return

def parse_function_content(divided_function_content, element, type_table):
    """
    Parsea el contenido de una función y lo convierte en estructuras ejecutables.
    element[6] contendrá una lista de instrucciones estructuradas.
    """
    for function_section in divided_function_content:
        function_section_stripped = function_section.strip()
        if not function_section_stripped:
            continue
            
        instruction = parse_instruction(function_section_stripped, type_table, element[1])
        if instruction:
            element[6].append(instruction)

def parse_instruction(section, type_table, function_name):
    """
    Convierte una sección de código en una estructura de datos ejecutable.
    Retorna un diccionario con el tipo de instrucción y sus componentes.
    """
    section = section.strip()
    if not section:
        return None
    
    # IMPRIMIR: imprimir(contenido); - Verificar PRIMERO antes de dividir en palabras
    # Esto es CRÍTICO para evitar que se confunda con una función
    if section.startswith("imprimir(") or section.startswith("imprimir ("):
        return parse_print_statement(section)
    
    section_divided = [word for word in section.split(' ') if word.strip()]
    if not section_divided:
        return None
    
    # Extraer la primera palabra antes de cualquier paréntesis
    first_word = section_divided[0].split('(')[0] if '(' in section_divided[0] else section_divided[0]
    
    # Verificar de nuevo imprimir por si había espacios
    if first_word == "imprimir":
        return parse_print_statement(section)
    
    # RETORNAR: retornar valor;
    elif first_word == "retornar":
        return parse_return_statement(section, section_divided)
    
    # CONDICIONAL SI: si (condicion){ ... }
    elif first_word == "si":
        return parse_if_statement(section, type_table, function_name)
    
    # CONDICIONAL SINOSI: sinosi (condicion){ ... }
    elif first_word == "sinosi":
        return parse_elseif_statement(section, type_table, function_name)
    
    # CONDICIONAL SINO: sino { ... }
    elif first_word == "sino":
        return parse_else_statement(section, type_table, function_name)
    
    # SWITCH CUANDO: cuando (variable){ caso valor: ... }
    elif first_word == "cuando":
        return parse_switch_statement(section, type_table, function_name)
    
    # BUCLE MIENTRAS: mientras (condicion){ ... }
    elif first_word == "mientras":
        return parse_while_statement(section, type_table, function_name)
    
    # BUCLE PARA: para (inicio; condicion; incremento){ ... }
    elif first_word == "para":
        return parse_for_statement(section, type_table, function_name)
    
    # LEER: variable = leer; - Verificar DESPUÉS de palabras clave de control
    # Esto evita que "mientras" sea detectado como "leer"
    elif "leer" in section and "=" in section and first_word not in type_table[0]:
        return parse_read_statement(section, section_divided, type_table)
    
    # DECLARACIÓN DE VARIABLE: tipo nombre = valor;
    # También incluye arreglos (tipo arreglo[...]), listas (tipo lista nombre) y estructuras personalizadas
    elif first_word in type_table[2] or first_word in [s['name'] for s in type_table[3]]:
        return parse_variable_declaration(section, section_divided, type_table)
    
    # Detectar si la segunda palabra es "arreglo" o "lista" para sintaxis: tipo arreglo[tamaño] nombre o tipo lista nombre
    elif len(section_divided) > 1 and (section_divided[1].startswith("arreglo") or section_divided[1] == "lista") and first_word in type_table[2]:
        return parse_variable_declaration(section, section_divided, type_table)
    
    # ASIGNACIÓN: variable = valor;
    elif "=" in section and first_word not in type_table[2]:
        return parse_assignment(section, section_divided)
    
    # LLAMADA A FUNCIÓN: nombreFuncion(parametros); - Solo si NO es una palabra reservada
    elif "(" in section and first_word not in type_table[0] and first_word not in ["imprimir", "leer"]:
        return parse_function_call(section)
    
    return None

def parse_variable_declaration(section, section_divided, type_table):
    """Parsea: tipo nombre = valor; o tipo arreglo[tamaño] nombre o lista nombre"""
    if not section_divided or len(section_divided) == 0:
        return None
    
    var_type = section_divided[0]
    
    # Detectar arreglos: tipo arreglo[tamaño] nombre = [valores]
    if len(section_divided) > 1 and section_divided[1].startswith("arreglo"):
        # El tipo base es section_divided[0]
        base_type = var_type
        
        # Extraer tamaño del arreglo
        bracket_start = section.find('[')
        bracket_end = section.find(']')
        
        if bracket_start == -1 or bracket_end == -1:
            return None
        
        size_str = section[bracket_start+1:bracket_end].strip()
        
        # Extraer nombre y valor
        after_bracket = section[bracket_end+1:].strip()
        if '=' in after_bracket:
            equal_pos = after_bracket.find('=')
            var_name = after_bracket[:equal_pos].strip()
            value_part = after_bracket[equal_pos+1:].strip().rstrip(';')
            value_expression = parse_expression(value_part)
        else:
            var_name = after_bracket.rstrip(';').strip()
            value_expression = None
        
        return {
            "type": "variable_declaration",
            "var_type": "arreglo",
            "base_type": base_type,
            "var_name": var_name,
            "array_size": parse_expression(size_str),
            "value": value_expression
        }
    
    # Detectar listas: tipo lista nombre = [valores]
    elif len(section_divided) > 1 and section_divided[1] == "lista":
        base_type = var_type
        
        if "=" not in section:
            if len(section_divided) < 3:
                return None
            return {
                "type": "variable_declaration",
                "var_type": "lista",
                "base_type": base_type,
                "var_name": section_divided[2].replace(';',''),
                "value": None
            }
        
        equal_pos = section.find('=')
        left_part = section[:equal_pos].strip()
        right_part = section[equal_pos+1:].strip().rstrip(';')
        
        parts = left_part.split()
        if len(parts) < 3:
            return None
        
        var_name = parts[2]
        value_expression = parse_expression(right_part)
        
        return {
            "type": "variable_declaration",
            "var_type": "lista",
            "base_type": base_type,
            "var_name": var_name,
            "value": value_expression
        }
    
    # Detectar estructuras: NombreStruct nombre = {...}
    elif var_type in [s['name'] for s in type_table[3]]:
        if "=" not in section:
            if len(section_divided) < 2:
                return None
            return {
                "type": "variable_declaration",
                "var_type": var_type,
                "var_name": section_divided[1].replace(';',''),
                "value": None
            }
        
        equal_pos = section.find('=')
        left_part = section[:equal_pos].strip()
        right_part = section[equal_pos+1:].strip().rstrip(';')
        
        parts = left_part.split()
        if len(parts) < 2:
            return None
        
        var_name = parts[1]
        value_expression = parse_expression(right_part)
        
        return {
            "type": "variable_declaration",
            "var_type": var_type,
            "var_name": var_name,
            "value": value_expression
        }
    
    # Variables normales
    if "=" not in section:
        if len(section_divided) < 2:
            return None
        return {
            "type": "variable_declaration",
            "var_type": var_type,
            "var_name": section_divided[1].replace(';',''),
            "value": None
        }
    
    equal_pos = section.find('=')
    left_part = section[:equal_pos].strip()
    right_part = section[equal_pos+1:].strip().rstrip(';')
    
    parts = left_part.split()
    if len(parts) < 2:
        return None
    
    var_name = parts[1]
    value_expression = parse_expression(right_part)
    
    return {
        "type": "variable_declaration",
        "var_type": var_type,
        "var_name": var_name,
        "value": value_expression
    }

def parse_assignment(section, section_divided):
    """Parsea: variable = valor; o arr[indice] = valor; o obj.campo = valor;"""
    equal_pos = section.find('=')
    left_part = section[:equal_pos].strip()
    value_part = section[equal_pos+1:].strip().rstrip(';')
    
    # Detectar asignación a índice: arr[i] = valor
    if '[' in left_part and ']' in left_part:
        bracket_pos = left_part.find('[')
        var_name = left_part[:bracket_pos].strip()
        bracket_end = left_part.rfind(']')
        index_expr = left_part[bracket_pos+1:bracket_end].strip()
        
        return {
            "type": "array_assignment",
            "array": var_name,
            "index": parse_expression(index_expr),
            "value": parse_expression(value_part)
        }
    
    # Detectar asignación a campo: obj.campo = valor
    elif '.' in left_part:
        dot_pos = left_part.find('.')
        var_name = left_part[:dot_pos].strip()
        field_name = left_part[dot_pos+1:].strip()
        
        return {
            "type": "field_assignment",
            "object": var_name,
            "field": field_name,
            "value": parse_expression(value_part)
        }
    
    # Asignación normal
    return {
        "type": "assignment",
        "var_name": left_part,
        "value": parse_expression(value_part)
    }

def parse_print_statement(section):
    """Parsea: imprimir(contenido);"""
    open_paren = section.find('(')
    close_paren = section.rfind(')')
    content = section[open_paren+1:close_paren].strip()
    
    # Parsear múltiples parámetros separados por coma
    params = []
    if content:
        # Dividir por comas, pero respetando paréntesis y comillas
        param_parts = split_by_comma(content)
        for param in param_parts:
            params.append(parse_expression(param.strip()))
    
    return {
        "type": "print",
        "content": params
    }

def parse_read_statement(section, section_divided, type_table):
    """Parsea: tipo variable = leer;"""
    equal_pos = section.find('=')
    left_part = section[:equal_pos].strip().split()
    
    if len(left_part) == 2 and left_part[0] in type_table[2]:
        return {
            "type": "read",
            "var_type": left_part[0],
            "var_name": left_part[1]
        }
    else:
        return {
            "type": "read",
            "var_type": None,
            "var_name": left_part[0]
        }

def parse_return_statement(section, section_divided):
    """Parsea: retornar valor;"""
    value_part = section[8:].strip().rstrip(';')
    
    return {
        "type": "return",
        "value": parse_expression(value_part) if value_part else None
    }

def parse_if_statement(section, type_table, function_name):
    """Parsea: si (condicion){ ... }"""
    open_paren = section.find('(')
    close_paren = find_matching_paren(section, open_paren)
    condition = section[open_paren+1:close_paren].strip()
    
    open_brace = section.find('{', close_paren)
    close_brace = find_matching_brace(section, open_brace)
    body = section[open_brace+1:close_brace].strip()
    
    return {
        "type": "if",
        "condition": parse_condition(condition),
        "body": parse_body(body, type_table, function_name)
    }

def parse_elseif_statement(section, type_table, function_name):
    """Parsea: sinosi (condicion){ ... }"""
    open_paren = section.find('(')
    close_paren = find_matching_paren(section, open_paren)
    condition = section[open_paren+1:close_paren].strip()
    
    open_brace = section.find('{', close_paren)
    close_brace = find_matching_brace(section, open_brace)
    body = section[open_brace+1:close_brace].strip()
    
    return {
        "type": "elseif",
        "condition": parse_condition(condition),
        "body": parse_body(body, type_table, function_name)
    }

def parse_else_statement(section, type_table, function_name):
    """Parsea: sino { ... }"""
    open_brace = section.find('{')
    close_brace = find_matching_brace(section, open_brace)
    body = section[open_brace+1:close_brace].strip()
    
    return {
        "type": "else",
        "body": parse_body(body, type_table, function_name)
    }

def parse_switch_statement(section, type_table, function_name):
    """Parsea: cuando (variable){ ... defecto: ... }"""
    open_paren = section.find('(')
    close_paren = find_matching_paren(section, open_paren)
    variable = section[open_paren+1:close_paren].strip()
    
    open_brace = section.find('{', close_paren)
    close_brace = find_matching_brace(section, open_brace)
    body = section[open_brace+1:close_brace].strip()
    
    cases = parse_switch_cases(body, type_table, function_name)
    
    return {
        "type": "switch",
        "variable": variable,
        "cases": cases
    }

def parse_switch_cases(body, type_table, function_name):
    """Parsea los casos dentro de un switch"""
    cases = []
    lines = body.split('\n')
    current_case = None
    
    for line in lines:
        line = line.strip()
        if line.startswith('caso '):
            if current_case:
                cases.append(current_case)
            colon_pos = line.find(':')
            value = line[5:colon_pos].strip()
            current_case = {
                "value": parse_expression(value),
                "instructions": []
            }
            # Si hay código después de los dos puntos
            after_colon = line[colon_pos+1:].strip()
            if after_colon and after_colon != 'terminar':
                inst = parse_instruction(after_colon, type_table, function_name)
                if inst:
                    current_case["instructions"].append(inst)
        elif line.startswith('defecto:'):
            if current_case:
                cases.append(current_case)
            current_case = {
                "value": "default",
                "instructions": []
            }
            after_colon = line[8:].strip()
            if after_colon and after_colon != 'terminar':
                inst = parse_instruction(after_colon, type_table, function_name)
                if inst:
                    current_case["instructions"].append(inst)
        elif line == 'terminar' or line.endswith(';terminar'):
            if current_case:
                cases.append(current_case)
                current_case = None
        elif line and current_case:
            line_clean = line.rstrip(';')
            inst = parse_instruction(line_clean, type_table, function_name)
            if inst:
                current_case["instructions"].append(inst)
    
    if current_case:
        cases.append(current_case)
    
    return cases

def parse_while_statement(section, type_table, function_name):
    """Parsea: mientras (condicion){ ... }"""
    open_paren = section.find('(')
    close_paren = find_matching_paren(section, open_paren)
    condition = section[open_paren+1:close_paren].strip()
    
    open_brace = section.find('{', close_paren)
    close_brace = find_matching_brace(section, open_brace)
    body = section[open_brace+1:close_brace].strip()
    
    return {
        "type": "while",
        "condition": parse_condition(condition),
        "body": parse_body(body, type_table, function_name)
    }

def parse_for_statement(section, type_table, function_name):
    """Parsea: para(inicio; condicion; incremento){ ... }"""
    open_paren = section.find('(')
    
    # Encontrar el paréntesis de cierre correspondiente
    close_paren = find_matching_paren(section, open_paren)
    params = section[open_paren+1:close_paren].strip()
    
    parts = params.split(';')
    init = parts[0].strip() if len(parts) > 0 else ""
    condition = parts[1].strip() if len(parts) > 1 else ""
    increment = parts[2].strip() if len(parts) > 2 else ""
    
    open_brace = section.find('{', close_paren)
    close_brace = find_matching_brace(section, open_brace)
    body = section[open_brace+1:close_brace].strip()
    
    # El incremento puede ser una asignación (i = i + 1) o una expresión (i++)
    increment_inst = None
    if increment:
        if '=' in increment:
            increment_inst = parse_assignment(increment, increment.split())
        else:
            increment_inst = parse_expression(increment)
    
    return {
        "type": "for",
        "init": parse_instruction(init, type_table, function_name) if init else None,
        "condition": parse_condition(condition),
        "increment": increment_inst,
        "body": parse_body(body, type_table, function_name)
    }

def parse_function_call(section):
    """Parsea: nombreFuncion(parametros);"""
    open_paren = section.find('(')
    function_name = section[:open_paren].strip()
    
    close_paren = section.rfind(')')
    params = section[open_paren+1:close_paren].strip()
    
    param_list = []
    if params:
        param_parts = split_by_comma(params)
        for param in param_parts:
            param_list.append(parse_expression(param.strip()))
    
    return {
        "type": "function_call",
        "function_name": function_name,
        "parameters": param_list
    }

def find_operator_position(expr, operator):
    """Encuentra la posición del operador fuera de comillas, paréntesis y corchetes"""
    in_quotes = False
    quote_char = None
    paren_count = 0
    bracket_count = 0
    
    i = 0
    while i < len(expr):
        char = expr[i]
        
        # Manejo de comillas
        if char in ['"', "'"] and not in_quotes:
            in_quotes = True
            quote_char = char
        elif char == quote_char and in_quotes:
            in_quotes = False
            quote_char = None
        
        # Solo buscar operadores fuera de comillas, paréntesis y corchetes
        if not in_quotes:
            if char == '(':
                paren_count += 1
            elif char == ')':
                paren_count -= 1
            elif char == '[':
                bracket_count += 1
            elif char == ']':
                bracket_count -= 1
            elif paren_count == 0 and bracket_count == 0:
                # Verificar si encontramos el operador
                if expr[i:i+len(operator)] == operator:
                    return i
        
        i += 1
    
    return -1

def parse_expression(expr):
    """
    Parsea una expresión con precedencia correcta de operadores.

    Precedencia (de menor a mayor):
    1. OR lógico (oo)
    2. AND lógico (yy)
    3. Comparación de igualdad (==, !=)
    4. Comparación relacional (<, >, <=, >=)
    5. Suma y resta (+, -)
    6. Multiplicación, división, módulo (*, /, %)
    7. Operador NOT (no)
    8. Literales, variables, llamadas a función, accesos
    """
    expr = expr.strip()

    if not expr:
        return {"expr_type": "empty", "value": None}

    # PASO 1: Remover paréntesis externos que encierran toda la expresión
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
            return parse_expression(expr[1:-1])

    # PASO 2: Detectar literales (no contienen operadores)

    # Arreglo literal: [1, 2, 3]
    if expr.startswith('[') and expr.endswith(']'):
        elements_str = expr[1:-1].strip()
        if not elements_str:
            return {"expr_type": "array_literal", "elements": []}

        elements = []
        parts = split_by_comma(elements_str)
        for part in parts:
            elements.append(parse_expression(part.strip()))

        return {"expr_type": "array_literal", "elements": elements}

    # Estructura literal: {campo1: valor1, campo2: valor2}
    if expr.startswith('{') and expr.endswith('}'):
        fields_str = expr[1:-1].strip()
        if not fields_str:
            return {"expr_type": "struct_literal", "fields": {}}

        fields = {}
        parts = split_by_comma(fields_str)
        for part in parts:
            if ':' in part:
                colon_pos = part.find(':')
                field_name = part[:colon_pos].strip()
                field_value = part[colon_pos+1:].strip()
                fields[field_name] = parse_expression(field_value)

        return {"expr_type": "struct_literal", "fields": fields}

    # Literal de texto (entre comillas)
    if (expr.startswith('"') and expr.endswith('"')):
        string_content = expr[1:-1]
        return {"expr_type": "string_literal", "value": string_content}

    # Literal de carácter (entre comillas simples)
    if (expr.startswith("'") and expr.endswith("'")):
        return {"expr_type": "char_literal", "value": expr[1:-1]}

    # Booleano
    if expr in ['verdadero', 'falso']:
        return {"expr_type": "bool_literal", "value": expr == 'verdadero'}

    # Nulo
    if expr == 'nulo':
        return {"expr_type": "null_literal", "value": None}

    # Número entero
    if expr.replace('-', '').replace(' ', '').isdigit():
        return {"expr_type": "int_literal", "value": int(expr)}

    # Número flotante
    if '.' in expr:
        temp = expr.replace('.', '').replace('-', '').replace(' ', '')
        if temp.isdigit():
            try:
                return {"expr_type": "float_literal", "value": float(expr)}
            except:
                pass

    # PASO 3: Buscar operadores con precedencia (de menor a mayor)
    # Esto asegura que se divida por el operador de menor precedencia primero

    # Precedencia 1: OR lógico (oo)
    for op in ['oo']:
        if ' ' + op + ' ' in expr:
            parts = expr.split(' ' + op + ' ', 1)
            return {
                "expr_type": "operation",
                "operator": op,
                "left": parse_expression(parts[0].strip()),
                "right": parse_expression(parts[1].strip())
            }

    # Precedencia 2: AND lógico (yy)
    for op in ['yy']:
        if ' ' + op + ' ' in expr:
            parts = expr.split(' ' + op + ' ', 1)
            return {
                "expr_type": "operation",
                "operator": op,
                "left": parse_expression(parts[0].strip()),
                "right": parse_expression(parts[1].strip())
            }

    # Precedencia 3: Comparación de igualdad (==, !=)
    for op in ['==', '!=']:
        op_pos = find_operator_position(expr, op)
        if op_pos != -1:
            left_part = expr[:op_pos].strip()
            right_part = expr[op_pos + len(op):].strip()
            if left_part and right_part:
                return {
                    "expr_type": "operation",
                    "operator": op,
                    "left": parse_expression(left_part),
                    "right": parse_expression(right_part)
                }

    # Precedencia 4: Comparación relacional (<, >, <=, >=)
    for op in ['<=', '>=', '<', '>']:
        op_pos = find_operator_position(expr, op)
        if op_pos != -1:
            left_part = expr[:op_pos].strip()
            right_part = expr[op_pos + len(op):].strip()
            if left_part and right_part:
                return {
                    "expr_type": "operation",
                    "operator": op,
                    "left": parse_expression(left_part),
                    "right": parse_expression(right_part)
                }

    # Precedencia 5: Suma y resta (+, -)
    # Buscar de derecha a izquierda para asociatividad izquierda
    for op in ['+', '-']:
        op_pos = find_rightmost_operator(expr, op)
        if op_pos != -1:
            left_part = expr[:op_pos].strip()
            right_part = expr[op_pos + len(op):].strip()
            if left_part and right_part:
                return {
                    "expr_type": "operation",
                    "operator": op,
                    "left": parse_expression(left_part),
                    "right": parse_expression(right_part)
                }

    # Precedencia 6: Multiplicación, división, módulo (*, /, %)
    for op in ['*', '/', '%']:
        op_pos = find_rightmost_operator(expr, op)
        if op_pos != -1:
            left_part = expr[:op_pos].strip()
            right_part = expr[op_pos + len(op):].strip()
            if left_part and right_part:
                return {
                    "expr_type": "operation",
                    "operator": op,
                    "left": parse_expression(left_part),
                    "right": parse_expression(right_part)
                }

    # Operadores de asignación compuesta (+=, -=, *=, /=)
    for op in ['+=', '-=', '*=', '/=']:
        op_pos = find_operator_position(expr, op)
        if op_pos != -1:
            left_part = expr[:op_pos].strip()
            right_part = expr[op_pos + len(op):].strip()
            if left_part and right_part:
                return {
                    "expr_type": "operation",
                    "operator": op,
                    "left": parse_expression(left_part),
                    "right": parse_expression(right_part)
                }

    # Precedencia 7: Operador NOT
    if expr.startswith('no '):
        return {
            "expr_type": "operation",
            "operator": "no",
            "operand": parse_expression(expr[3:].strip())
        }

    # PASO 4: Detectar accesos y llamadas (máxima precedencia)

    # Acceso a índice: variable[indice]
    if '[' in expr and ']' in expr and not expr.startswith('['):
        bracket_pos = expr.find('[')
        var_name = expr[:bracket_pos].strip()
        bracket_end = expr.rfind(']')
        index_expr = expr[bracket_pos+1:bracket_end].strip()

        # Verificar que el nombre de la variable sea válido (no contenga operadores)
        if var_name and not any(op in var_name for op in ['+', '-', '*', '/', '%', '==', '!=', '<', '>', 'yy', 'oo']):
            return {
                "expr_type": "array_access",
                "array": var_name,
                "index": parse_expression(index_expr)
            }

    # Acceso a campo: variable.campo
    if '.' in expr:
        # Verificar que NO sea un número flotante
        temp = expr.replace('.', '').replace('-', '').replace(' ', '')
        if not temp.isdigit():
            dot_pos = expr.find('.')
            var_name = expr[:dot_pos].strip()
            field_name = expr[dot_pos+1:].strip()

            # Validar que ambos lados del punto sean identificadores válidos
            if var_name and field_name and var_name.replace('_', '').isalnum() and field_name.replace('_', '').isalnum():
                return {
                    "expr_type": "field_access",
                    "object": var_name,
                    "field": field_name
                }

    # Llamada a función
    if '(' in expr and ')' in expr:
        func_name = expr[:expr.find('(')].strip()
        # Solo si es un identificador válido y NO es una palabra reservada
        if func_name and func_name.replace('_', '').isalnum() and func_name not in ['imprimir', 'leer', 'si', 'sino', 'sinosi', 'cuando', 'mientras', 'para']:
            return parse_function_call(expr)

    # Variable
    return {"expr_type": "variable", "name": expr}

def find_rightmost_operator(expr, operator):
    """
    Encuentra la posición del operador más a la derecha fuera de paréntesis, corchetes y comillas.
    Esto es importante para asociatividad izquierda: a + b + c debe evaluarse como (a + b) + c
    """
    in_quotes = False
    quote_char = None
    paren_count = 0
    bracket_count = 0
    last_pos = -1

    i = 0
    while i < len(expr):
        char = expr[i]

        # Manejo de comillas
        if char in ['"', "'"] and (i == 0 or expr[i-1] != '\\'):
            if not in_quotes:
                in_quotes = True
                quote_char = char
            elif char == quote_char:
                in_quotes = False
                quote_char = None

        # Solo buscar operadores fuera de comillas, paréntesis y corchetes
        if not in_quotes:
            if char == '(':
                paren_count += 1
            elif char == ')':
                paren_count -= 1
            elif char == '[':
                bracket_count += 1
            elif char == ']':
                bracket_count -= 1
            elif paren_count == 0 and bracket_count == 0:
                # Verificar si encontramos el operador
                if expr[i:i+len(operator)] == operator:
                    # Asegurarse de que no es parte de un operador más largo
                    if operator in ['+', '-', '*', '/'] and i + 1 < len(expr) and expr[i+1] == '=':
                        i += 1
                        continue
                    last_pos = i

        i += 1

    return last_pos

def parse_condition(condition):
    """Parsea una condición (para if, while, etc.)"""
    return parse_expression(condition)

def parse_body(body, type_table, function_name):
    """Parsea el cuerpo de una estructura (if, while, for, etc.)"""
    instructions = []
    
    if not body or not body.strip():
        return instructions
    
    # Dividir por punto y coma, pero respetando llaves
    statements = split_statements(body)
    
    for statement in statements:
        statement = statement.strip()
        if not statement:
            continue
        
        # Parsear la instrucción
        inst = parse_instruction(statement, type_table, function_name)
        if inst:
            instructions.append(inst)
    
    return instructions

def split_statements(body):
    """Divide el cuerpo en declaraciones respetando llaves"""
    if not body or not body.strip():
        return []
    
    statements = []
    current = ""
    brace_count = 0
    paren_count = 0
    in_quotes = False
    quote_char = None
    
    for char in body:
        current += char
        
        # Manejo de comillas
        if char in ['"', "'"] and not in_quotes:
            in_quotes = True
            quote_char = char
        elif char == quote_char and in_quotes:
            in_quotes = False
            quote_char = None
        
        # Solo contar llaves y paréntesis fuera de comillas
        if not in_quotes:
            if char == '{':
                brace_count += 1
            elif char == '}':
                brace_count -= 1
            elif char == '(':
                paren_count += 1
            elif char == ')':
                paren_count -= 1
            elif char == ';' and brace_count == 0 and paren_count == 0:
                statements.append(current[:-1].strip())
                current = ""
    
    if current.strip():
        statements.append(current.strip())
    
    return statements

def split_by_comma(text):
    """Divide por comas respetando paréntesis y comillas"""
    parts = []
    current = ""
    paren_count = 0
    in_quotes = False
    quote_char = None
    
    for char in text:
        if char in ['"', "'"] and not in_quotes:
            in_quotes = True
            quote_char = char
            current += char
        elif char == quote_char and in_quotes:
            in_quotes = False
            quote_char = None
            current += char
        elif char == '(' and not in_quotes:
            paren_count += 1
            current += char
        elif char == ')' and not in_quotes:
            paren_count -= 1
            current += char
        elif char == ',' and paren_count == 0 and not in_quotes:
            parts.append(current.strip())
            current = ""
        else:
            current += char
    
    if current.strip():
        parts.append(current.strip())
    
    return parts

def find_matching_brace(text, open_pos):
    """Encuentra la llave de cierre correspondiente"""
    count = 0
    for i in range(open_pos, len(text)):
        if text[i] == '{':
            count += 1
        elif text[i] == '}':
            count -= 1
            if count == 0:
                return i
    return len(text) - 1

def find_matching_paren(text, open_pos):
    """Encuentra el paréntesis de cierre correspondiente"""
    count = 0
    for i in range(open_pos, len(text)):
        if text[i] == '(':
            count += 1
        elif text[i] == ')':
            count -= 1
            if count == 0:
                return i
    return len(text) - 1
    
def validMethodName( _name, type_table, output, tk):
    #Revizar que el nombre que se quiera usar no sea una palabra restringida
    for element in type_table[0]:
        if(element==_name):
            output.insert(tk.END, f'Un identificador no puede ser una palabra restringida. \n')
            return False
    #Revizar que el nombre que se quiera usar no sea un nombre ya utilizado
    for element in type_table[1]:
        if(element[0]==_name):
            output.insert(tk.END, f'Un mismo identificador esta siendo usado multiples veces. \n')
            return False
    return True

def validMethodType(type, type_table):
    print("type",type)
    if not type.strip():
        return True
    
    # Verificar si es un tipo compuesto (arreglo o lista)
    if 'arreglo[' in type or ' lista' in type:
        # Extraer el tipo base
        words = type.split()
        if len(words) >= 2:
            base_type = words[0]
            # Validar que el tipo base sea válido
            for element in type_table[2]:
                if element == base_type:
                    return True
        return False
    
    # Verificar si es una estructura personalizada
    for struct in type_table[3]:
        if struct['name'] == type:
            return True
    
    # Verificar tipos simples
    for element in type_table[2]:
        if element == type:
            return True
    
    return False

def findBraces(_internal_not_function_braces, content):
    open_braces = []
    for idx, char in enumerate(content):
        if(char == '{'):
            open_braces.append(idx)
        elif(char == '}'):
            _internal_not_function_braces.append([open_braces.pop(),idx])
    return