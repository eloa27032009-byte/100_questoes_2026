import importlib # acessa arquivos  

while True:
    n = input("\nQual questão testar? (0 para sair): ")
    if n == '0': # forma para encerrar o programa
        break
    
    try:# ele arruma se der algo errado
       
        modulo = importlib.import_module(f"questão {n}") # importa um texto de forma dinamica
        getattr(modulo, f"q_{n}")() # decide qual atributo quer acessar enquanto o programa roda 
    except Exception:# ele interrompe o fluxo normal das intruções, durante a execução
        
        print("[!] Questão não encontrada ou erro na execução.")
        
        #explique o erro
    