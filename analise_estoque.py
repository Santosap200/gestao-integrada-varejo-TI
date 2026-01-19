import pandas as pd
from datetime import datetime

# Simulação da estrutura de dados utilizada para análise de estoque
#codigo exemplar nao usando dados reais da empresa
# O objetivo era identificar produtos "parados" para liberar espaço e criar promoções

class GestorEstoque:
    def __init__(self, data_arquivo):
        # Em produção, isso lia arquivos Excel exportados do sistema da loja
        self.dados = pd.DataFrame(data_arquivo)

    def identificar_produtos_obsoletos(self, dias_sem_venda):
        """
        Filtra produtos que não vendem há X dias para ação promocional
        e desocupação de espaço.
        """
        hoje = datetime.now()
        # Lógica para calcular dias parado
        # (Simplificada para demonstração)
        print(f"--- RELATÓRIO DE PRODUTOS PARADOS (+{dias_sem_venda} dias) ---")

        # Filtra produtos antigos
        produtos_criticos = self.dados[self.dados['dias_estoque'] > dias_sem_venda]

        return produtos_criticos

# Dados fictícios baseados na realidade do depósito
dados_deposito = {
    'id_produto': [101, 102, 103, 104],
    'nome': ['Câmera IP Wifi', 'Roteador Antigo', 'Kit Casa Inteligente', 'Cabo Rede CAT5'],
    'quantidade': [15, 50, 8, 200],
    'dias_estoque': [30, 365, 45, 120] # Dias desde a última movimentação
}

analise = GestorEstoque(dados_deposito)

# Identificando produtos parados há mais de 3 meses (90 dias) para promoção urgente
relatorio = analise.identificar_produtos_obsoletos(90)

print(relatorio)

# Ações tomadas com base nestes dados:
# 1. Criação de promoção para 'Roteador Antigo'
# 2. Reorganização física do 'Cabo Rede CAT5' para área de menor acesso
