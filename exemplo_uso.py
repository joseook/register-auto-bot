# -*- coding: utf-8 -*-

"""
Exemplo de Uso do Bot Universal de Cadastro
Demonstra diferentes formas de usar o bot aprimorado.
"""

from bot_universal import BotUniversalCadastro
from detector_campos import DetectorCampos

def exemplo_basico():
    """
    Exemplo básico usando configuração padrão.
    """
    print("=== EXEMPLO BÁSICO ===")
    
    # Cria bot com configuração padrão
    bot = BotUniversalCadastro()
    
    # Executa cadastro
    sucesso = bot.executar_cadastro()
    
    if sucesso:
        print("✅ Cadastro realizado com sucesso!")
    else:
        print("❌ Falha no cadastro")

def exemplo_configuracao_personalizada():
    """
    Exemplo usando configuração personalizada.
    """
    print("\n=== EXEMPLO COM CONFIGURAÇÃO PERSONALIZADA ===")
    
    # Usa configuração específica
    bot = BotUniversalCadastro("config_exemplos/amazon.json")
    
    # Executa em modo headless (sem interface gráfica)
    bot.headless = True
    sucesso = bot.executar_cadastro()
    
    if sucesso:
        print("✅ Cadastro na Amazon realizado com sucesso!")
    else:
        print("❌ Falha no cadastro na Amazon")

def exemplo_deteccao_automatica():
    """
    Exemplo de detecção automática de campos.
    """
    print("\n=== EXEMPLO DE DETECÇÃO AUTOMÁTICA ===")
    
    # URL para análise
    url = "https://ecommerce-playground.lambdatest.io/index.php?route=account/register"
    
    # Detecta campos automaticamente
    detector = DetectorCampos(headless=True)
    config = detector.analisar_pagina(url)
    
    if config:
        # Salva configuração detectada
        detector.salvar_configuracao(config, "config_auto_detectado.json")
        
        # Usa configuração detectada
        bot = BotUniversalCadastro("config_auto_detectado.json", headless=True)
        sucesso = bot.executar_cadastro()
        
        if sucesso:
            print("✅ Cadastro com configuração auto-detectada realizado!")
        else:
            print("❌ Falha no cadastro com configuração auto-detectada")
    else:
        print("❌ Falha na detecção automática")

def exemplo_multiplos_sites():
    """
    Exemplo de cadastro em múltiplos sites.
    """
    print("\n=== EXEMPLO MÚLTIPLOS SITES ===")
    
    sites = [
        "config_exemplos/amazon.json",
        "config_exemplos/github.json"
    ]
    
    for config_file in sites:
        print(f"\n--- Testando {config_file} ---")
        
        try:
            bot = BotUniversalCadastro(config_file, headless=True)
            sucesso = bot.executar_cadastro()
            
            if sucesso:
                print(f"✅ Sucesso em {config_file}")
            else:
                print(f"❌ Falha em {config_file}")
                
        except Exception as e:
            print(f"❌ Erro em {config_file}: {e}")

def main():
    """
    Executa todos os exemplos.
    """
    print("🤖 BOT UNIVERSAL DE CADASTRO - EXEMPLOS DE USO")
    print("=" * 60)
    
    try:
        # Exemplo básico
        exemplo_basico()
        
        # Exemplo com configuração personalizada
        # exemplo_configuracao_personalizada()
        
        # Exemplo de detecção automática
        # exemplo_deteccao_automatica()
        
        # Exemplo múltiplos sites
        # exemplo_multiplos_sites()
        
    except KeyboardInterrupt:
        print("\n⏹️ Execução interrompida pelo usuário")
    except Exception as e:
        print(f"\n❌ Erro durante execução: {e}")
    
    print("\n🏁 Exemplos finalizados!")

if __name__ == "__main__":
    main()
