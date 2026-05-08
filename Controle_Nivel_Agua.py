from colorama import Fore, Style, init

# 1. Inicialização
init()

# 2. Dados do sistema
situacoes = [
    "Muito baixo (crítico)", 
    "Baixo",                 
    "Médio",                 
    "Alto",                  
    "Muito alto (alerta)"    
]

# 3. Função de processamento
def monitorar_reservatorio(nivel):
    mensagem = situacoes[nivel - 1]
    
    if nivel == 1:
        cor = Fore.RED
    elif nivel == 2:
        cor = Fore.YELLOW
    elif nivel == 3:
        cor = Fore.GREEN
    elif nivel == 4:
        cor = Fore.CYAN
    elif nivel == 5:
        cor = Fore.BLUE
    
    # O comando Style.RESET_ALL tem a função de restaurar o estilo padrão de cores do terminal
    print(f"Nível {nivel}: {cor}{mensagem}{Style.RESET_ALL}")

# 4. Execução da Simulação
print("-" * 40)
print("RELATÓRIO DE NÍVEIS DO RESERVATÓRIO")
print("-" * 40)

for n in range(1, 6):
    monitorar_reservatorio(n)

print("-" * 40)
