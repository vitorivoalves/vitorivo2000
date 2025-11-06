# vm.py

class VM:
    """
    Nossa Máquina Virtual (VM) agora é uma classe.
    Ela guarda a pilha e a memória de variáveis como atributos de instância,
    permitindo que o estado (memória) persista entre execuções.
    """
    
    def __init__(self, interactive=False):
        self.stack = []       # A pilha (stack) de operações
        self.variaveis = {}   # A memória (armazenamento de vars)
        self.interactive = interactive # Modo interativo (para suprimir msgs)

    def execute_chunk(self, bytecode):
        """
        Executa um "pedaço" (chunk) de bytecode.
        O Instruction Pointer (ip) é local para cada chunk,
        mas a pilha e as variáveis são persistentes (self).
        """
        
        if not self.interactive:
            print("--- [Início da Execução da VM] ---")

        ip = 0 # Instruction Pointer
        
        while ip < len(bytecode):
            instrucao = bytecode[ip]
            op_code = instrucao[0] 

            if op_code == 'PUSH_CONST':
                valor = instrucao[1]
                self.stack.append(valor)
            
            elif op_code == 'STORE_VAR':
                var_nome = instrucao[1]
                valor = self.stack.pop()
                self.variaveis[var_nome] = valor

            elif op_code == 'LOAD_VAR':
                var_nome = instrucao[1]
                # Verifica se a variável existe antes de a carregar
                if var_nome not in self.variaveis:
                    raise NameError(f"Erro de VM: Variável '{var_nome}' não definida.")
                valor = self.variaveis[var_nome]
                self.stack.append(valor)
                
            elif op_code == 'PRINT':
                valor = self.stack.pop()
                print(valor)

            elif op_code == 'ADD':
                valor2 = self.stack.pop()
                valor1 = self.stack.pop()
                self.stack.append(valor1 + valor2)

            elif op_code == 'SUB':
                valor2 = self.stack.pop()
                valor1 = self.stack.pop()
                self.stack.append(valor1 - valor2)

            elif op_code == 'MUL':
                valor2 = self.stack.pop()
                valor1 = self.stack.pop()
                self.stack.append(valor1 * valor2)

            elif op_code == 'DIV':
                valor2 = self.stack.pop()
                valor1 = self.stack.pop()
                if valor2 == 0:
                    raise ZeroDivisionError("Erro de VM: Tentativa de divisão por zero")
                self.stack.append(valor1 // valor2) 

            else:
                raise SystemError(f"Erro de VM: Operação desconhecida {op_code}")
                
            ip += 1 

        if not self.interactive:
            print("--- [Fim da Execução da VM] ---")