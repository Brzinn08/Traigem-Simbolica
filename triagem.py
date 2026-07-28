
# Função de triagem baseada em regras (Paradigma Simbólico)
def triagem_simbolica(queixa):
    # Transforma todo o texto em letras minúsculas para facilitar a busca
    queixa = queixa.lower()
    
    # Regra 1: Casos de emergência
    if "sangue" in queixa or "desmaio" in queixa or "respirar" in queixa:
        return "ALTA: Vá ao hospital imediatamente."
    
    # Regra 2: Casos médios
    elif "febre" in queixa or "dor forte" in queixa:
        return "MÉDIA: Agende uma consulta para hoje."
        
    # Regra 3: Casos leves
    elif "dor" in queixa or "incômodo" in queixa:
        return "BAIXA: Observe os sintomas."
    
    # Regra 4: Erro ou não reconhecimento
    else:
        return "ERRO: Não compreendi a queixa. Seja mais específico."

# ==========================================
# ÁREA DE TESTES
# ==========================================

print("--- TESTES PADRÃO ---")
print("1.", triagem_simbolica("Minha cabeça dói um pouco."))
print("2.", triagem_simbolica("Sinto uma pressão no peito e falta de ar."))
print("\n") # Apenas para pular uma linha visualmente no terminal

print("--- O TESTE DE FALHA ---")
# A IA entenderia, mas vamos ver o que o Python faz com sinônimos não programados.
print("3.", triagem_simbolica("Não consigo puxar o ar e minha visão escureceu."))
print("\n")

print("--- TESTE DE ROBUSTEZ (STRESS TEST) ---")
# Uma frase complexa com negação e sintomas graves que não usam as palavras-chave exatas.
print("4.", triagem_simbolica("Não estou com febre, na verdade estou gelado e tremendo muito, sentindo uma pontada fina no braço esquerdo."))
