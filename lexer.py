# lexer.py
import re

# Definição dos nossos "tipos" de tokens
TOKENS_DEF = [
    # Palavras-chave
    ('VAR',     r'VAR'),
    ('PRINT',   r'PRINT'),
    
    # Símbolos
    ('ID',      r'[a-zA-Z_]\w*'),
    ('NUM',     r'\d+'),
    ('STRING',  r'"[^"]*"'),
    ('EQ',      r'='),

    # --- NOVOS TOKS MATEMÁTICOS ---
    ('ADD',     r'\+'), # +
    ('SUB',     r'-'), # -
    ('MUL',     r'\*'), # *
    ('DIV',     r'/'), # /
    # --- FIM DOS NOVOS TOKS ---

    # Ignorados
    ('NEWLINE', r'\n'),
    ('SPACE',   r'[ \t]+'),
    
    # Erros
    ('ERROR',   r'.'),
]

# Compila as expressões regulares para eficiência
TOKENS_RE = [(tipo, re.compile(padrao)) for tipo, padrao in TOKENS_DEF]

def lexer(codigo_fonte):
    """
    Função principal do Lexer.
    Recebe o código fonte (string) e retorna uma lista de tokens.
    """
    tokens = []
    posicao = 0 

    while posicao < len(codigo_fonte):
        match = None
        for tipo_token, regex in TOKENS_RE:
            match = regex.match(codigo_fonte, posicao)
            if match:
                valor = match.group(0) 
                
                # Ignoramos tokens que não são úteis
                if tipo_token not in ('SPACE', 'NEWLINE'):
                    if tipo_token == 'STRING':
                        valor = valor[1:-1]
                    
                    tokens.append((tipo_token, valor))
                
                posicao = match.end(0)
                break 
        
        if not match:
            raise SyntaxError(f"Erro de Lexer: Caractere inesperado em {posicao}")
            
    return tokens