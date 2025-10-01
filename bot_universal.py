# -*- coding: utf-8 -*-

"""
Bot Universal de Cadastro - Versão Aprimorada
Permite automação de registro em qualquer site através de configuração flexível.
"""

import time
import json
import argparse
from typing import Dict, List, Optional, Any
from faker import Faker
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.chrome.options import Options as ChromeOptions
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException, ElementNotInteractableException

class BotUniversalCadastro:
    """
    Classe principal para automação universal de cadastro em sites.
    """
    
    def __init__(self, config_file: str = "config.json", headless: bool = False):
        """
        Inicializa o bot com configurações.
        
        Args:
            config_file: Caminho para o arquivo de configuração JSON
            headless: Se True, executa o navegador em modo headless (sem interface gráfica)
        """
        self.config_file = config_file
        self.headless = headless
        self.driver = None
        self.wait = None
        self.fake = Faker('pt_BR')
        self.config = self._carregar_configuracao()
        
    def _carregar_configuracao(self) -> Dict[str, Any]:
        """
        Carrega a configuração do arquivo JSON.
        
        Returns:
            Dicionário com as configurações do site
        """
        try:
            with open(self.config_file, 'r', encoding='utf-8') as f:
                return json.load(f)
        except FileNotFoundError:
            print(f"[ERRO] Arquivo de configuração '{self.config_file}' não encontrado!")
            print("Criando arquivo de configuração padrão...")
            self._criar_configuracao_padrao()
            return self._carregar_configuracao()
        except json.JSONDecodeError as e:
            print(f"[ERRO] Erro ao decodificar JSON: {e}")
            raise
    
    def _criar_configuracao_padrao(self):
        """
        Cria um arquivo de configuração padrão para o site de teste.
        """
        config_padrao = {
            "site": {
                "nome": "LambdaTest E-commerce Playground",
                "url": "https://ecommerce-playground.lambdatest.io/index.php?route=account/register",
                "timeout": 10
            },
            "campos": {
                "primeiro_nome": {
                    "localizador": "id",
                    "valor": "input-firstname",
                    "tipo": "texto"
                },
                "ultimo_nome": {
                    "localizador": "id", 
                    "valor": "input-lastname",
                    "tipo": "texto"
                },
                "email": {
                    "localizador": "id",
                    "valor": "input-email", 
                    "tipo": "email"
                },
                "telefone": {
                    "localizador": "id",
                    "valor": "input-telephone",
                    "tipo": "telefone"
                },
                "senha": {
                    "localizador": "id",
                    "valor": "input-password",
                    "tipo": "senha"
                },
                "confirmar_senha": {
                    "localizador": "id",
                    "valor": "input-confirm",
                    "tipo": "senha"
                }
            },
            "elementos_especiais": {
                "checkbox_privacidade": {
                    "localizador": "id",
                    "valor": "input-agree",
                    "tipo": "checkbox",
                    "obrigatorio": True
                },
                "botao_submit": {
                    "localizador": "css_selector",
                    "valor": "input[value='Continue']",
                    "tipo": "botao"
                }
            },
            "validacao_sucesso": {
                "tipo": "titulo_contem",
                "valor": "Your Account Has Been Created!"
            },
            "configuracoes_avancadas": {
                "scroll_antes_interacao": True,
                "pausa_entre_campos": 0.5,
                "tentar_multiplos_localizadores": True
            }
        }
        
        with open(self.config_file, 'w', encoding='utf-8') as f:
            json.dump(config_padrao, f, indent=4, ensure_ascii=False)
        
        print(f"[INFO] Arquivo de configuração '{self.config_file}' criado com sucesso!")
    
    def _gerar_dados_usuario(self) -> Dict[str, str]:
        """
        Gera dados falsos para o usuário baseado nos tipos de campo configurados.
        
        Returns:
            Dicionário com os dados do usuário
        """
        primeiro_nome = self.fake.first_name()
        ultimo_nome = self.fake.last_name()
        
        dados = {
            "primeiro_nome": primeiro_nome,
            "ultimo_nome": ultimo_nome,
            "email": f"{primeiro_nome.lower()}.{ultimo_nome.lower()}@{self.fake.free_email_domain()}",
            "telefone": self.fake.phone_number(),
            "senha": self.fake.password(length=12, special_chars=True, digits=True, upper_case=True, lower_case=True),
            "confirmar_senha": ""  # Será preenchido com a mesma senha
        }
        
        # Confirma a senha
        dados["confirmar_senha"] = dados["senha"]
        
        return dados
    
    def _configurar_navegador(self):
        """
        Configura e inicializa o navegador Chrome.
        """
        print("[INFO] Configurando navegador...")
        
        chrome_options = ChromeOptions()
        
        if self.headless:
            chrome_options.add_argument("--headless")
        
        # Opções para melhor compatibilidade
        chrome_options.add_argument("--no-sandbox")
        chrome_options.add_argument("--disable-dev-shm-usage")
        chrome_options.add_argument("--disable-gpu")
        chrome_options.add_argument("--window-size=1920,1080")
        
        # Desabilita notificações e popups
        chrome_options.add_argument("--disable-notifications")
        chrome_options.add_argument("--disable-popup-blocking")
        
        try:
            self.driver = webdriver.Chrome(
                service=ChromeService(ChromeDriverManager().install()),
                options=chrome_options
            )
            self.wait = WebDriverWait(self.driver, self.config["site"]["timeout"])
            print("[INFO] Navegador configurado com sucesso!")
        except Exception as e:
            print(f"[ERRO] Falha ao configurar navegador: {e}")
            raise
    
    def _encontrar_elemento(self, localizador: str, valor: str) -> Optional[Any]:
        """
        Encontra um elemento usando diferentes tipos de localizadores.
        
        Args:
            localizador: Tipo de localizador (id, class, css_selector, xpath, name, tag)
            valor: Valor do localizador
            
        Returns:
            Elemento encontrado ou None
        """
        mapeamento_localizadores = {
            "id": By.ID,
            "class": By.CLASS_NAME,
            "css_selector": By.CSS_SELECTOR,
            "xpath": By.XPATH,
            "name": By.NAME,
            "tag": By.TAG_NAME,
            "link_text": By.LINK_TEXT,
            "partial_link_text": By.PARTIAL_LINK_TEXT
        }
        
        try:
            by_type = mapeamento_localizadores.get(localizador.lower())
            if not by_type:
                raise ValueError(f"Tipo de localizador inválido: {localizador}")
            
            return self.driver.find_element(by_type, valor)
        except NoSuchElementException:
            return None
    
    def _preencher_campo(self, nome_campo: str, valor: str, config_campo: Dict[str, Any]) -> bool:
        """
        Preenche um campo específico do formulário.
        
        Args:
            nome_campo: Nome do campo na configuração
            valor: Valor a ser inserido
            config_campo: Configuração do campo
            
        Returns:
            True se preenchido com sucesso, False caso contrário
        """
        try:
            localizador = config_campo["localizador"]
            valor_localizador = config_campo["valor"]
            
            # Tenta encontrar o elemento
            elemento = self._encontrar_elemento(localizador, valor_localizador)
            
            if not elemento:
                print(f"[AVISO] Campo '{nome_campo}' não encontrado com {localizador}: {valor_localizador}")
                return False
            
            # Scroll para o elemento se necessário
            if self.config["configuracoes_avancadas"]["scroll_antes_interacao"]:
                self.driver.execute_script("arguments[0].scrollIntoView(true);", elemento)
                time.sleep(0.5)
            
            # Limpa o campo e preenche
            elemento.clear()
            elemento.send_keys(valor)
            
            print(f"[INFO] Campo '{nome_campo}' preenchido com sucesso")
            return True
            
        except ElementNotInteractableException:
            print(f"[ERRO] Campo '{nome_campo}' não é interativo")
            return False
        except Exception as e:
            print(f"[ERRO] Erro ao preencher campo '{nome_campo}': {e}")
            return False
    
    def _interagir_elemento_especial(self, nome_elemento: str, config_elemento: Dict[str, Any]) -> bool:
        """
        Interage com elementos especiais como checkboxes e botões.
        
        Args:
            nome_elemento: Nome do elemento na configuração
            config_elemento: Configuração do elemento
            
        Returns:
            True se interação bem-sucedida, False caso contrário
        """
        try:
            localizador = config_elemento["localizador"]
            valor_localizador = config_elemento["valor"]
            tipo = config_elemento["tipo"]
            
            elemento = self._encontrar_elemento(localizador, valor_localizador)
            
            if not elemento:
                print(f"[AVISO] Elemento '{nome_elemento}' não encontrado")
                return False
            
            # Scroll para o elemento
            if self.config["configuracoes_avancadas"]["scroll_antes_interacao"]:
                self.driver.execute_script("arguments[0].scrollIntoView(true);", elemento)
                time.sleep(0.5)
            
            if tipo == "checkbox":
                if not elemento.is_selected():
                    elemento.click()
                print(f"[INFO] Checkbox '{nome_elemento}' marcado")
            elif tipo == "botao":
                elemento.click()
                print(f"[INFO] Botão '{nome_elemento}' clicado")
            
            return True
            
        except Exception as e:
            print(f"[ERRO] Erro ao interagir com elemento '{nome_elemento}': {e}")
            return False
    
    def _verificar_sucesso(self) -> bool:
        """
        Verifica se o cadastro foi realizado com sucesso.
        
        Returns:
            True se bem-sucedido, False caso contrário
        """
        try:
            config_validacao = self.config["validacao_sucesso"]
            tipo = config_validacao["tipo"]
            valor = config_validacao["valor"]
            
            if tipo == "titulo_contem":
                self.wait.until(EC.title_contains(valor))
                return True
            elif tipo == "url_contem":
                self.wait.until(lambda driver: valor in driver.current_url)
                return True
            elif tipo == "elemento_visivel":
                localizador = config_validacao.get("localizador", "id")
                elemento = self._encontrar_elemento(localizador, valor)
                if elemento and elemento.is_displayed():
                    return True
            
            return False
            
        except TimeoutException:
            print("[AVISO] Timeout ao verificar sucesso do cadastro")
            return False
        except Exception as e:
            print(f"[ERRO] Erro ao verificar sucesso: {e}")
            return False
    
    def executar_cadastro(self) -> bool:
        """
        Executa o processo completo de cadastro.
        
        Returns:
            True se cadastro bem-sucedido, False caso contrário
        """
        print(">>> INICIANDO BOT UNIVERSAL DE CADASTRO <<<")
        print(f"[INFO] Site: {self.config['site']['nome']}")
        print(f"[INFO] URL: {self.config['site']['url']}")
        
        # Gera dados do usuário
        dados_usuario = self._gerar_dados_usuario()
        print(f"[INFO] Dados gerados para: {dados_usuario['email']}")
        
        try:
            # Configura navegador
            self._configurar_navegador()
            
            # Acessa a página
            print(f"[INFO] Acessando: {self.config['site']['url']}")
            self.driver.get(self.config['site']['url'])
            
            # Aguarda página carregar
            time.sleep(2)
            
            # Preenche campos do formulário
            print("[INFO] Preenchendo formulário...")
            campos_preenchidos = 0
            
            for nome_campo, config_campo in self.config["campos"].items():
                if nome_campo in dados_usuario:
                    valor = dados_usuario[nome_campo]
                    if self._preencher_campo(nome_campo, valor, config_campo):
                        campos_preenchidos += 1
                    
                    # Pausa entre campos
                    time.sleep(self.config["configuracoes_avancadas"]["pausa_entre_campos"])
            
            print(f"[INFO] {campos_preenchidos} campos preenchidos")
            
            # Interage com elementos especiais
            print("[INFO] Interagindo com elementos especiais...")
            for nome_elemento, config_elemento in self.config["elementos_especiais"].items():
                self._interagir_elemento_especial(nome_elemento, config_elemento)
                time.sleep(0.5)
            
            # Verifica sucesso
            print("[INFO] Verificando resultado...")
            sucesso = self._verificar_sucesso()
            
            if sucesso:
                print("\n" + "="*60)
                print(">>> CADASTRO REALIZADO COM SUCESSO! <<<")
                print("="*60)
                print(f"    Nome: {dados_usuario['primeiro_nome']} {dados_usuario['ultimo_nome']}")
                print(f"    E-mail: {dados_usuario['email']}")
                print(f"    Telefone: {dados_usuario['telefone']}")
                print(f"    Senha: {dados_usuario['senha']}")
                print("="*60)
                return True
            else:
                print("\n>>> FALHA NO CADASTRO <<<")
                print("Verifique a configuração ou se o site mudou.")
                return False
                
        except Exception as e:
            print(f"\n>>> ERRO DURANTE A EXECUÇÃO <<<")
            print(f"Detalhes: {e}")
            return False
            
        finally:
            if self.driver:
                print("[INFO] Fechando navegador em 5 segundos...")
                time.sleep(5)
                self.driver.quit()
                print(">>> BOT FINALIZADO <<<")

def main():
    """
    Função principal com interface de linha de comando.
    """
    parser = argparse.ArgumentParser(description="Bot Universal de Cadastro")
    parser.add_argument("--config", "-c", default="config.json", 
                       help="Arquivo de configuração JSON (padrão: config.json)")
    parser.add_argument("--headless", "-h", action="store_true", 
                       help="Executar em modo headless (sem interface gráfica)")
    parser.add_argument("--criar-config", action="store_true",
                       help="Criar arquivo de configuração padrão e sair")
    
    args = parser.parse_args()
    
    if args.criar_config:
        bot = BotUniversalCadastro(args.config)
        print(f"Arquivo de configuração '{args.config}' criado com sucesso!")
        return
    
    try:
        bot = BotUniversalCadastro(args.config, args.headless)
        sucesso = bot.executar_cadastro()
        exit(0 if sucesso else 1)
    except KeyboardInterrupt:
        print("\n[INFO] Execução interrompida pelo usuário")
        exit(1)
    except Exception as e:
        print(f"[ERRO] Erro fatal: {e}")
        exit(1)

if __name__ == "__main__":
    main()
