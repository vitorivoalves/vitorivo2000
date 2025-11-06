# compiler.py

def _gerar_bytecode_valor(token_tipo, token_valor):
    """Função auxiliar para gerar bytecode para um único valor."""
    if token_tipo == 'ID':
        return [('LOAD_VAR', token_valor)]
    elif token_tipo == 'NUM':
        return [('PUSH_CONST', int(token_valor))]
    elif token_tipo == 'STRING':
        return [('PUSH_CONST', token_valor)]
    raise SyntaxError(f"Tipo de valor inesperado: {token_tipo}")

def compiler(tokens):
    """
    Função principal do Compilador.
    Recebe a lista de tokens do Lexer e retorna o Bytecode.
    """
    bytecode = []
    pos = 0 

    while pos < len(tokens):
        token_tipo, token_valor = tokens[pos]

        # --- Regra 1: Definição de Variável (VAR x = 10) ---
        if token_tipo == 'VAR':
            # Gramática: VAR ID EQ (NUM ou STRING)
            var_nome = tokens[pos + 1][1] 
            valor_tipo, valor_val = tokens[pos + 3]
            
            # Gera bytecode para o valor e depois armazena
            bytecode.extend(_gerar_bytecode_valor(valor_tipo, valor_val))
            bytecode.append(('STORE_VAR', var_nome))
            
            pos += 4
            continue

        # --- Regra 2: Comando PRINT (AGORA COM EXPRESSÕES) ---
        if token_tipo == 'PRINT':
            pos += 1 # Avança para depois do 'PRINT'
            
            # Pega o primeiro valor
            valor1_tipo, valor1_val = tokens[pos]
            bytecode.extend(_gerar_bytecode_valor(valor1_tipo, valor1_val))
            pos += 1
            
            # Verifica se há uma operação (ex: + 5)
            if pos < len(tokens) and tokens[pos][0] in ('ADD', 'SUB', 'MUL', 'DIV'):
                op_tipo, op_val = tokens[pos]
                pos += 1
                
                # Pega o segundo valor
                valor2_tipo, valor2_val = tokens[pos]
                bytecode.extend(_gerar_bytecode_valor(valor2_tipo, valor2_val))
                pos += 1
                
                # Adiciona a instrução de operação (ex: 'ADD')
                # O token_tipo (ex: 'ADD') é o mesmo nome do nosso opcode!
                bytecode.append((op_tipo,)) 
            
            # Finalmente, adiciona a instrução PRINT
            bytecode.append(('PRINT',))
            continue
            
        raise SyntaxError(f"Erro de Sintaxe: Token inesperado {token_tipo} (valor {token_valor})")

    return bytecode