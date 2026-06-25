import time

class AccessibilityAuditor:
    """Classe responsável por auditar a acessibilidade visual de sistemas de informação para idosos."""
    
    def __init__(self):
        # Diretrizes baseadas na WCAG adaptadas para a sensibilidade visual da terceira idade
        self.min_font_size = 16  # Fontes menores que 16px geram exclusão visual grave
        self.high_contrast_combinations = ["preto/branco", "branco/preto", "azul_escuro/branco", "amarelo/preto"]

    def avaliar_interface(self, tamanho_fonte: int, combinacao_cor: str, possui_negrito: bool) -> dict:
        score = 50
        alertas = []
        cor_lower = combinacao_cor.lower().replace(" ", "")

        # 1. Auditoria de tamanho de texto para presbiopia
        if tamanho_fonte < self.min_font_size:
            score -= 25
            alertas.append(f"Erro Crítico: Fonte de {tamanho_fonte}px é muito pequena para usuários idosos. Mínimo recomendado: 16px.")
        else:
            score += 15
            alertas.append(f"Sucesso: Tamanho de fonte ({tamanho_fonte}px) adequado para leitura na terceira idade.")

        # 2. Auditoria de contraste cromático
        if cor_lower in [c.replace("/", "") for c in self.high_contrast_combinations]:
            score += 25
            alertas.append(f"Sucesso: Combinação de cores ({combinacao_cor}) possui excelente taxa de contraste.")
        else:
            score -= 20
            alertas.append(f"Alerta de Contraste: A combinação '{combinacao_cor}' pode apresentar baixa legibilidade para olhos cansados.")

        # 3. Peso do negrito como fator de apoio
        if possui_negrito:
            score += 10
            alertas.append("Otimização: O uso de negrito auxilia na retenção e leitura dos elementos.")

        # Normalização dos limites
        score = max(0, min(100, score))
        
        if score < 50:
            status = "EXCLUDENTE - Gera barreiras severas para a terceira idade"
        elif score < 80:
            status = "ACEITÁVEL - Funcional, mas necessita de ajustes de inclusão"
        else:
            status = "TOTALMENTE ACESSÍVEL - Promove a inclusão digital plena"

        return {"score": score, "status": status, "alertas": alertas}


class SocietyEngine:
    """Mecanismo que simula o impacto social do sistema de informação na comunidade."""
    
    def __init__(self):
        self.auditor = AccessibilityAuditor()

    def processar_analise(self, nome_tela: str, tamanho_fonte: int, combinacao_cor: str, possui_negrito: bool):
        print("=" * 80)
        print(f" AUDITANDO TELA: {nome_tela.upper()} | SISTEMAS DE INFORMAÇÃO E SOCIEDADE")
        print("=" * 80)
        print("[Analisando barreiras digitais e parâmetros de exclusão...]")
        time.sleep(0.3)
        
        resultado = self.auditor.avaliar_interface(tamanho_fonte, combinacao_cor, possui_negrito)
        
        print(f"\n> ÍNDICE DE INCLUSÃO DIGITAL: {resultado['score']}/100")
        print(f"> DIAGNÓSTICO: {resultado['status']}")
        print("\n> PARECER TÉCNICO COMPUTAÇÃO E SOCIEDADE:")
        for alerta in resultado['alertas']:
            print(f"  [*] {alerta}")
        print("=" * 80 + "\n")


if __name__ == "__main__":
    print("INICIANDO SISTEMA ACESSITECH - EXTENSÃO WYDEN 2026")
    engine = SocietyEngine()
    
    # Caso de Teste 1: Interface excludente típica de aplicativos modernos
    engine.processar_analise(
        nome_tela="Menu de Agendamento de Consultas", 
        tamanho_fonte=12, 
        combinacao_cor="Cinza Claro / Branco", 
        possui_negrito=False
    )
    
    # Caso de Teste 2: Interface corrigida e adaptada socialmente
    engine.processar_analise(
        nome_tela="Portal da Associação de Moradores", 
        tamanho_fonte=18, 
        combinacao_cor="Preto / Branco", 
        possui_negrito=True
    )