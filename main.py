# main.py
import sys 

from lexer import lexer
from compiler import compiler
from vm import VM 

def main():
    if len(sys.argv) > 1:
        arquivo_fonte = sys.argv[1]
    else:
        arquivo_fonte = "meu_programa.simple" 

    print(f"Passo 1: Lendo o código-fonte de '{arquivo_fonte}'...")
    try:
        with open(arquivo_fonte, 'r', encoding='utf-8') as f:
            codigo = f.read()
    except FileNotFoundError:
        print(f"ERRO: Arquivo '{arquivo_fonte}' não encontrado.")
        return
    except Exception as e:
        print(f"Erro ao ler arquivo: {e}")
        return

    # --- FASE DE COMPILAÇÃO ---
    print("\n--- [INÍCIO DA COMPILAÇÃO] ---")

    try:
        # Passo 2: Análise Léxica (Lexer)
        print("Passo 2: Executando o Lexer...")
        tokens = lexer(codigo)
        
        # --- (NOVO) IMPRESSÃO DOS TOKENS ---
        print("\n--- TOKENS (Saída do Passo 2) ---")
        for token in tokens:
            print(token)
        print("----------------------------------\n")
        # --- FIM DA IMPRESSÃO ---

        # Passo 3: Compilação (Compiler)
        print("Passo 3: Executando o Compilador (Gerando Bytecode)...")
        bytecode = compiler(tokens)
        
        # --- (NOVO) IMPRESSÃO DO BYTECODE ---
        print("\n--- BYTECODE (Saída do Passo 3) ---")
        for i, instrucao in enumerate(bytecode):
            # Formata para 4 dígitos (ex: 0001) para parecer "Assembly"
            print(f"{i:04d} {instrucao}")
        print("----------------------------------\n")
        # --- FIM DA IMPRESSÃO ---
        
        print("--- [COMPILAÇÃO CONCLUÍDA] ---\n")

        # --- FASE DE EXECUÇÃO ---
        print("Passo 4: Iniciando a Máquina Virtual (VM)...")
        
        vm_instancia = VM(interactive=False) 
        vm_instancia.execute_chunk(bytecode)

    except (SyntaxError, SystemError, ZeroDivisionError, NameError, IndexError) as e:
        print(f"\n--- ❌ ERRO DURANTE O PROCESSO ---")
        print(f"{e}")
    except Exception as e:
        print(f"\n--- ❌ ERRO INESPERADO ---")
        print(f"Ocorreu um erro: {e}")


if __name__ == "__main__":
    main()