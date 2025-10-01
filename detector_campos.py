# -*- coding: utf-8 -*-

"""
Detector Automático de Campos de Formulário
Utilitário para analisar uma página e detectar automaticamente campos de formulário.
"""

import json
import time
from typing import Dict, List, Any
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.chrome.options import Options as ChromeOptions
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class DetectorCampos:
    """
    Classe para detectar automaticamente campos de formulário em páginas web.
    """
    
    def __init__(self, headless: bool = False):
        """
        Inicializa o detector.
        
        Args:
            headless: Se True, executa o navegador em modo headless
        """
        self.headless = headless
        self.driver = None
        
    def _configurar_navegador(self):
        """
        Configura o navegador para análise.
        """
        chrome_options = ChromeOptions()
        
        if self.headless:
            chrome_options.add_argument("--headless")
        
        chrome_options.add_argument("--no-sandbox")
        chrome_options.add_argument("--disable-dev-shm-usage")
        chrome_options.add_argument("--window-size=1920,1080")
        
        self.driver = webdriver.Chrome(
            service=ChromeService(ChromeDriverManager().install()),
            options=chrome_options
        )
    
    def _detectar_tipo_campo(self, elemento) -> str:
        """
        Detecta o tipo de campo baseado em suas propriedades.
        
        Args:
            elemento: Elemento web detectado
            
        Returns:
            Tipo do campo detectado
        """
        tag_name = elemento.tag_name.lower()
        input_type = elemento.get_attribute("type") or ""
        name = elemento.get_attribute("name") or ""
        id_attr = elemento.get_attribute("id") or ""
        
        # Mapeamento de tipos baseado em atributos
        if tag_name == "input":
            if input_type in ["email", "text"]:
                if any(keyword in (name + id_attr).lower() for keyword in ["email", "mail"]):
                    return "email"
                elif any(keyword in (name + id_attr).lower() for keyword in ["phone", "telephone", "tel"]):
                    return "telefone"
                elif any(keyword in (name + id_attr).lower() for keyword in ["first", "name", "nome"]):
                    return "primeiro_nome"
                elif any(keyword in (name + id_attr).lower() for keyword in ["last", "surname", "sobrenome"]):
                    return "ultimo_nome"
                else:
                    return "texto"
            elif input_type == "password":
                return "senha"
            elif input_type == "checkbox":
                return "checkbox"
            elif input_type == "radio":
                return "radio"
            elif input_type == "submit":
                return "botao"
            elif input_type == "button":
                return "botao"
        elif tag_name == "select":
            return "select"
        elif tag_name == "textarea":
            return "textarea"
        elif tag_name == "button":
            return "botao"
        
        return "desconhecido"
    
    def _obter_localizador_otimizado(self, elemento) -> Dict[str, str]:
        """
        Determina o melhor localizador para um elemento.
        
        Args:
            elemento: Elemento web
            
        Returns:
            Dicionário com tipo e valor do localizador
        """
        # Prioridade: ID > Name > Class > CSS Selector > XPath
        
        # Tenta ID primeiro
        id_attr = elemento.get_attribute("id")
        if id_attr and id_attr.strip():
            return {"tipo": "id", "valor": id_attr}
        
        # Tenta Name
        name_attr = elemento.get_attribute("name")
        if name_attr and name_attr.strip():
            return {"tipo": "name", "valor": name_attr}
        
        # Tenta Class
        class_attr = elemento.get_attribute("class")
        if class_attr and class_attr.strip():
            # Pega apenas a primeira classe
            first_class = class_attr.split()[0]
            return {"tipo": "class", "valor": first_class}
        
        # Fallback para CSS Selector
        try:
            # Gera um seletor CSS baseado no elemento
            tag = elemento.tag_name
            if id_attr:
                return {"tipo": "css_selector", "valor": f"{tag}#{id_attr}"}
            elif class_attr:
                first_class = class_attr.split()[0]
                return {"tipo": "css_selector", "valor": f"{tag}.{first_class}"}
            else:
                return {"tipo": "css_selector", "valor": tag}
        except:
            return {"tipo": "xpath", "valor": "//*"}
    
    def analisar_pagina(self, url: str) -> Dict[str, Any]:
        """
        Analisa uma página e detecta campos de formulário.
        
        Args:
            url: URL da página para análise
            
        Returns:
            Dicionário com configuração detectada
        """
        print(f"[INFO] Analisando página: {url}")
        
        try:
            self._configurar_navegador()
            self.driver.get(url)
            
            # Aguarda página carregar
            time.sleep(3)
            
            # Detecta formulários
            formularios = self.driver.find_elements(By.TAG_NAME, "form")
            print(f"[INFO] Encontrados {len(formularios)} formulário(s)")
            
            config = {
                "site": {
                    "nome": f"Site detectado - {url}",
                    "url": url,
                    "timeout": 10
                },
                "campos": {},
                "elementos_especiais": {},
                "validacao_sucesso": {
                    "tipo": "titulo_contem",
                    "valor": "Success"
                },
                "configuracoes_avancadas": {
                    "scroll_antes_interacao": True,
                    "pausa_entre_campos": 0.5,
                    "tentar_multiplos_localizadores": True
                }
            }
            
            # Analisa cada formulário
            for i, formulario in enumerate(formularios):
                print(f"[INFO] Analisando formulário {i+1}")
                
                # Encontra todos os inputs, selects e textareas
                elementos = formulario.find_elements(By.XPATH, ".//input | .//select | .//textarea | .//button")
                
                for elemento in elementos:
                    try:
                        # Detecta tipo do campo
                        tipo_campo = self._detectar_tipo_campo(elemento)
                        
                        # Obtém localizador otimizado
                        localizador = self._obter_localizador_otimizado(elemento)
                        
                        # Obtém atributos úteis
                        name = elemento.get_attribute("name") or ""
                        id_attr = elemento.get_attribute("id") or ""
                        placeholder = elemento.get_attribute("placeholder") or ""
                        
                        # Cria nome do campo
                        nome_campo = name or id_attr or f"campo_{tipo_campo}_{len(config['campos'])}"
                        
                        # Organiza campos por categoria
                        if tipo_campo in ["primeiro_nome", "ultimo_nome", "email", "telefone", "senha", "texto"]:
                            config["campos"][nome_campo] = {
                                "localizador": localizador["tipo"],
                                "valor": localizador["valor"],
                                "tipo": tipo_campo,
                                "placeholder": placeholder
                            }
                        elif tipo_campo in ["checkbox", "radio", "select", "botao"]:
                            config["elementos_especiais"][nome_campo] = {
                                "localizador": localizador["tipo"],
                                "valor": localizador["valor"],
                                "tipo": tipo_campo,
                                "placeholder": placeholder
                            }
                        
                        print(f"[DETECTADO] {tipo_campo}: {nome_campo} ({localizador['tipo']}: {localizador['valor']})")
                        
                    except Exception as e:
                        print(f"[AVISO] Erro ao analisar elemento: {e}")
                        continue
            
            return config
            
        except Exception as e:
            print(f"[ERRO] Falha na análise: {e}")
            return {}
        
        finally:
            if self.driver:
                self.driver.quit()
    
    def salvar_configuracao(self, config: Dict[str, Any], arquivo: str = "config_detectado.json"):
        """
        Salva a configuração detectada em arquivo JSON.
        
        Args:
            config: Configuração detectada
            arquivo: Nome do arquivo para salvar
        """
        try:
            with open(arquivo, 'w', encoding='utf-8') as f:
                json.dump(config, f, indent=4, ensure_ascii=False)
            print(f"[INFO] Configuração salva em: {arquivo}")
        except Exception as e:
            print(f"[ERRO] Falha ao salvar configuração: {e}")

def main():
    """
    Função principal para uso via linha de comando.
    """
    import argparse
    
    parser = argparse.ArgumentParser(description="Detector Automático de Campos de Formulário")
    parser.add_argument("url", help="URL da página para análise")
    parser.add_argument("--output", "-o", default="config_detectado.json",
                       help="Arquivo de saída (padrão: config_detectado.json)")
    parser.add_argument("--headless", action="store_true",
                       help="Executar em modo headless")
    
    args = parser.parse_args()
    
    detector = DetectorCampos(headless=args.headless)
    config = detector.analisar_pagina(args.url)
    
    if config:
        detector.salvar_configuracao(config, args.output)
        print(f"\n[SUCESSO] Análise concluída! Use o arquivo '{args.output}' com o bot universal.")
    else:
        print("\n[ERRO] Falha na análise da página.")

if __name__ == "__main__":
    main()
