# -*- coding: utf-8 -*-

"""
Script de Instalação e Configuração do Bot Universal de Cadastro
"""

import os
import sys
import subprocess
import json
from pathlib import Path

def verificar_python():
    """
    Verifica se o Python está instalado e na versão correta.
    """
    print("🐍 Verificando Python...")
    
    try:
        version = sys.version_info
        if version.major < 3 or (version.major == 3 and version.minor < 7):
            print("❌ Python 3.7+ é necessário!")
            print(f"   Versão atual: {version.major}.{version.minor}.{version.micro}")
            return False
        
        print(f"✅ Python {version.major}.{version.minor}.{version.micro} encontrado!")
        return True
        
    except Exception as e:
        print(f"❌ Erro ao verificar Python: {e}")
        return False

def instalar_dependencias():
    """
    Instala as dependências necessárias.
    """
    print("\n📦 Instalando dependências...")
    
    try:
        subprocess.check_call([
            sys.executable, "-m", "pip", "install", "-r", "requirements.txt"
        ])
        print("✅ Dependências instaladas com sucesso!")
        return True
        
    except subprocess.CalledProcessError as e:
        print(f"❌ Erro ao instalar dependências: {e}")
        return False
    except Exception as e:
        print(f"❌ Erro inesperado: {e}")
        return False

def verificar_chrome():
    """
    Verifica se o Google Chrome está instalado.
    """
    print("\n🌐 Verificando Google Chrome...")
    
    # Caminhos comuns do Chrome no Windows
    chrome_paths = [
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
        os.path.expanduser(r"~\AppData\Local\Google\Chrome\Application\chrome.exe")
    ]
    
    for path in chrome_paths:
        if os.path.exists(path):
            print("✅ Google Chrome encontrado!")
            return True
    
    print("⚠️ Google Chrome não encontrado nos caminhos padrão.")
    print("   Certifique-se de que o Chrome está instalado.")
    return False

def criar_estrutura_diretorios():
    """
    Cria a estrutura de diretórios necessária.
    """
    print("\n📁 Criando estrutura de diretórios...")
    
    try:
        # Cria diretório de exemplos se não existir
        Path("config_exemplos").mkdir(exist_ok=True)
        
        # Cria diretório de logs se não existir
        Path("logs").mkdir(exist_ok=True)
        
        print("✅ Estrutura de diretórios criada!")
        return True
        
    except Exception as e:
        print(f"❌ Erro ao criar diretórios: {e}")
        return False

def testar_importacoes():
    """
    Testa se todas as importações funcionam corretamente.
    """
    print("\n🧪 Testando importações...")
    
    try:
        import selenium
        print("✅ Selenium importado com sucesso!")
        
        import faker
        print("✅ Faker importado com sucesso!")
        
        from webdriver_manager.chrome import ChromeDriverManager
        print("✅ WebDriver Manager importado com sucesso!")
        
        return True
        
    except ImportError as e:
        print(f"❌ Erro na importação: {e}")
        return False

def criar_script_teste():
    """
    Cria um script de teste básico.
    """
    print("\n🧪 Criando script de teste...")
    
    script_teste = '''# -*- coding: utf-8 -*-

"""
Script de Teste do Bot Universal de Cadastro
"""

from bot_universal import BotUniversalCadastro

def teste_basico():
    """
    Teste básico do bot.
    """
    print("🧪 Iniciando teste básico...")
    
    try:
        # Cria bot com configuração padrão
        bot = BotUniversalCadastro()
        
        # Executa teste (modo headless para não abrir janela)
        bot.headless = True
        sucesso = bot.executar_cadastro()
        
        if sucesso:
            print("✅ Teste básico passou!")
            return True
        else:
            print("❌ Teste básico falhou!")
            return False
            
    except Exception as e:
        print(f"❌ Erro durante teste: {e}")
        return False

if __name__ == "__main__":
    print("🤖 TESTE DO BOT UNIVERSAL DE CADASTRO")
    print("=" * 50)
    
    if teste_basico():
        print("\\n🎉 Todos os testes passaram!")
        print("O bot está pronto para uso!")
    else:
        print("\\n💥 Alguns testes falharam!")
        print("Verifique a configuração e tente novamente.")
'''
    
    try:
        with open("teste_bot.py", "w", encoding="utf-8") as f:
            f.write(script_teste)
        print("✅ Script de teste criado!")
        return True
        
    except Exception as e:
        print(f"❌ Erro ao criar script de teste: {e}")
        return False

def mostrar_instrucoes():
    """
    Mostra instruções de uso.
    """
    print("\n" + "="*60)
    print("🎉 INSTALAÇÃO CONCLUÍDA COM SUCESSO!")
    print("="*60)
    
    print("\n📋 PRÓXIMOS PASSOS:")
    print("1. Execute o teste básico:")
    print("   python teste_bot.py")
    
    print("\n2. Use o bot com configuração padrão:")
    print("   python bot_universal.py")
    
    print("\n3. Detecte campos automaticamente:")
    print("   python detector_campos.py https://exemplo.com/registro")
    
    print("\n4. Use configurações personalizadas:")
    print("   python bot_universal.py --config config_exemplos/amazon.json")
    
    print("\n5. Execute em modo headless:")
    print("   python bot_universal.py --headless")
    
    print("\n📚 DOCUMENTAÇÃO:")
    print("- README.md: Documentação básica")
    print("- README_AVANCADO.md: Documentação completa")
    print("- exemplo_uso.py: Exemplos práticos")
    
    print("\n⚠️ IMPORTANTE:")
    print("- Use apenas em sites de teste ou com permissão")
    print("- Respeite os termos de uso dos sites")
    print("- O bot é para fins educacionais e de automação legítima")
    
    print("\n🤖 Bot Universal de Cadastro está pronto para uso!")

def main():
    """
    Função principal de instalação.
    """
    print("🤖 BOT UNIVERSAL DE CADASTRO - INSTALAÇÃO")
    print("=" * 50)
    
    # Lista de verificações
    verificacoes = [
        ("Python", verificar_python),
        ("Dependências", instalar_dependencias),
        ("Chrome", verificar_chrome),
        ("Estrutura", criar_estrutura_diretorios),
        ("Importações", testar_importacoes),
        ("Script de Teste", criar_script_teste)
    ]
    
    sucessos = 0
    total = len(verificacoes)
    
    for nome, funcao in verificacoes:
        try:
            if funcao():
                sucessos += 1
            else:
                print(f"⚠️ {nome} falhou, mas continuando...")
        except Exception as e:
            print(f"❌ Erro em {nome}: {e}")
    
    print(f"\n📊 RESULTADO: {sucessos}/{total} verificações passaram")
    
    if sucessos >= total - 1:  # Permite 1 falha
        mostrar_instrucoes()
    else:
        print("\n💥 INSTALAÇÃO FALHOU!")
        print("Verifique os erros acima e tente novamente.")
        return False
    
    return True

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n⏹️ Instalação interrompida pelo usuário")
    except Exception as e:
        print(f"\n❌ Erro fatal durante instalação: {e}")
