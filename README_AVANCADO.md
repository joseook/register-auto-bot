# Bot Universal de Cadastro - Versão Avançada

## 🚀 Visão Geral

Este é um bot de automação web **universal** e **altamente configurável** que permite realizar cadastros automáticos em **qualquer site** através de arquivos de configuração JSON. A versão aprimorada inclui:

- ✅ **Configuração flexível** via arquivos JSON
- ✅ **Detecção automática** de campos de formulário
- ✅ **Suporte a múltiplos localizadores** (ID, Class, CSS, XPath, etc.)
- ✅ **Interface de linha de comando** completa
- ✅ **Modo headless** para execução em servidores
- ✅ **Tratamento robusto de erros**
- ✅ **Validação de sucesso** configurável
- ✅ **Exemplos para sites populares**

## 📁 Estrutura do Projeto

```
register-auto-bot/
├── bot_educacional.py          # Versão original (educacional)
├── bot_universal.py            # Versão avançada (universal)
├── detector_campos.py          # Detector automático de campos
├── exemplo_uso.py              # Exemplos de uso
├── config.json                 # Configuração padrão
├── config_exemplos/            # Configurações para sites populares
│   ├── amazon.json
│   ├── facebook.json
│   └── github.json
├── requirements.txt            # Dependências
├── README.md                   # Documentação original
└── README_AVANCADO.md          # Esta documentação
```

## 🛠️ Instalação

### Pré-requisitos

- Python 3.7+
- Google Chrome instalado
- Conexão com internet

### Instalação das Dependências

```bash
pip install -r requirements.txt
```

## 🎯 Uso Básico

### 1. Uso com Configuração Padrão

```bash
python bot_universal.py
```

### 2. Uso com Configuração Personalizada

```bash
python bot_universal.py --config config_exemplos/amazon.json
```

### 3. Uso em Modo Headless

```bash
python bot_universal.py --headless
```

### 4. Criar Configuração Padrão

```bash
python bot_universal.py --criar-config
```

## 🔍 Detecção Automática de Campos

### Analisar uma Página Automaticamente

```bash
python detector_campos.py https://exemplo.com/registro
```

### Salvar Configuração Detectada

```bash
python detector_campos.py https://exemplo.com/registro --output minha_config.json
```

### Usar Configuração Detectada

```bash
python bot_universal.py --config minha_config.json
```

## 📋 Estrutura do Arquivo de Configuração

```json
{
    "site": {
        "nome": "Nome do Site",
        "url": "https://exemplo.com/registro",
        "timeout": 10
    },
    "campos": {
        "nome_do_campo": {
            "localizador": "id|class|css_selector|xpath|name|tag",
            "valor": "valor_do_localizador",
            "tipo": "texto|email|telefone|senha|primeiro_nome|ultimo_nome"
        }
    },
    "elementos_especiais": {
        "nome_do_elemento": {
            "localizador": "id|class|css_selector|xpath|name|tag",
            "valor": "valor_do_localizador",
            "tipo": "checkbox|radio|select|botao",
            "obrigatorio": true|false
        }
    },
    "validacao_sucesso": {
        "tipo": "titulo_contem|url_contem|elemento_visivel",
        "valor": "valor_para_verificar"
    },
    "configuracoes_avancadas": {
        "scroll_antes_interacao": true,
        "pausa_entre_campos": 0.5,
        "tentar_multiplos_localizadores": true
    }
}
```

## 🎨 Tipos de Localizadores Suportados

| Tipo | Descrição | Exemplo |
|------|-----------|---------|
| `id` | Por ID do elemento | `"input-email"` |
| `class` | Por classe CSS | `"form-control"` |
| `css_selector` | Seletor CSS | `"input[type='email']"` |
| `xpath` | Expressão XPath | `"//input[@name='email']"` |
| `name` | Por atributo name | `"email"` |
| `tag` | Por tag HTML | `"input"` |
| `link_text` | Por texto do link | `"Clique aqui"` |
| `partial_link_text` | Por texto parcial | `"Clique"` |

## 🔧 Tipos de Validação de Sucesso

| Tipo | Descrição | Exemplo |
|------|-----------|---------|
| `titulo_contem` | Verifica se o título contém texto | `"Account Created"` |
| `url_contem` | Verifica se a URL contém texto | `"success"` |
| `elemento_visivel` | Verifica se elemento está visível | `"success-message"` |

## 📚 Exemplos Práticos

### Exemplo 1: Site Simples

```json
{
    "site": {
        "nome": "Meu Site",
        "url": "https://meusite.com/registro",
        "timeout": 10
    },
    "campos": {
        "nome": {
            "localizador": "id",
            "valor": "nome",
            "tipo": "texto"
        },
        "email": {
            "localizador": "id",
            "valor": "email",
            "tipo": "email"
        },
        "senha": {
            "localizador": "id",
            "valor": "senha",
            "tipo": "senha"
        }
    },
    "elementos_especiais": {
        "botao_submit": {
            "localizador": "id",
            "valor": "submit",
            "tipo": "botao"
        }
    },
    "validacao_sucesso": {
        "tipo": "titulo_contem",
        "valor": "Sucesso"
    }
}
```

### Exemplo 2: Site com Checkbox

```json
{
    "elementos_especiais": {
        "aceitar_termos": {
            "localizador": "id",
            "valor": "aceitar-termos",
            "tipo": "checkbox",
            "obrigatorio": true
        }
    }
}
```

### Exemplo 3: Site com Select

```json
{
    "elementos_especiais": {
        "pais": {
            "localizador": "id",
            "valor": "pais",
            "tipo": "select",
            "valor_selecionado": "Brasil"
        }
    }
}
```

## 🚀 Funcionalidades Avançadas

### 1. Modo Headless

Execute o bot sem interface gráfica (útil para servidores):

```bash
python bot_universal.py --headless
```

### 2. Múltiplas Configurações

Teste diferentes sites rapidamente:

```bash
# Amazon
python bot_universal.py --config config_exemplos/amazon.json

# GitHub
python bot_universal.py --config config_exemplos/github.json

# Facebook
python bot_universal.py --config config_exemplos/facebook.json
```

### 3. Detecção Automática

Para sites novos, use o detector automático:

```bash
# Detecta campos automaticamente
python detector_campos.py https://novosite.com/registro

# Usa configuração detectada
python bot_universal.py --config config_detectado.json
```

### 4. Programação com Python

```python
from bot_universal import BotUniversalCadastro

# Cria bot
bot = BotUniversalCadastro("minha_config.json", headless=True)

# Executa cadastro
sucesso = bot.executar_cadastro()

if sucesso:
    print("✅ Sucesso!")
else:
    print("❌ Falha!")
```

## 🛡️ Tratamento de Erros

O bot inclui tratamento robusto de erros:

- **TimeoutException**: Elemento não encontrado no tempo limite
- **NoSuchElementException**: Elemento não existe na página
- **ElementNotInteractableException**: Elemento não é interativo
- **WebDriverException**: Problemas com o navegador

## 📊 Logs e Debugging

O bot fornece logs detalhados:

```
[INFO] Configurando navegador...
[INFO] Navegador configurado com sucesso!
[INFO] Acessando: https://exemplo.com/registro
[INFO] Dados gerados para: joao.silva@email.com
[INFO] Preenchendo formulário...
[INFO] Campo 'nome' preenchido com sucesso
[INFO] Campo 'email' preenchido com sucesso
[INFO] Checkbox 'aceitar_termos' marcado
[INFO] Botão 'submit' clicado
[INFO] Verificando resultado...
>>> CADASTRO REALIZADO COM SUCESSO! <<<
```

## 🔧 Personalização Avançada

### Configurações de Performance

```json
{
    "configuracoes_avancadas": {
        "scroll_antes_interacao": true,
        "pausa_entre_campos": 0.5,
        "tentar_multiplos_localizadores": true
    }
}
```

### Timeout Personalizado

```json
{
    "site": {
        "timeout": 15
    }
}
```

### Validação Customizada

```json
{
    "validacao_sucesso": {
        "tipo": "elemento_visivel",
        "localizador": "class",
        "valor": "success-message"
    }
}
```

## 🎯 Casos de Uso

### 1. Testes de Software
- Teste de formulários de cadastro
- Validação de fluxos de usuário
- Testes de regressão

### 2. Automação de Processos
- Cadastro em massa
- Migração de dados
- Integração com sistemas

### 3. Desenvolvimento
- Prototipagem rápida
- Validação de interfaces
- Testes de usabilidade

## ⚠️ Considerações Importantes

### Ética e Legalidade
- ✅ Use apenas em sites de teste ou com permissão
- ✅ Respeite os termos de uso dos sites
- ✅ Não abuse de recursos de servidores
- ❌ Não use para spam ou atividades maliciosas

### Performance
- Use modo headless em servidores
- Ajuste timeouts conforme necessário
- Monitore uso de recursos

### Manutenção
- Sites podem mudar seus seletores
- Atualize configurações regularmente
- Use detecção automática para novos sites

## 🆘 Solução de Problemas

### Erro: "ChromeDriver not found"
```bash
# O webdriver-manager resolve automaticamente
pip install --upgrade webdriver-manager
```

### Erro: "Element not found"
- Verifique se o site está acessível
- Use o detector automático para atualizar seletores
- Aumente o timeout se necessário

### Bot muito lento
- Reduza `pausa_entre_campos`
- Use modo headless
- Ajuste timeout

### Site mudou
- Execute detector automático novamente
- Atualize arquivo de configuração
- Verifique se URL ainda está correta

## 📈 Próximos Passos

1. **Teste com seu site**: Use o detector automático
2. **Personalize configuração**: Ajuste conforme necessário
3. **Automatize processos**: Integre com seus workflows
4. **Monitore resultados**: Acompanhe logs e sucessos

## 🤝 Contribuições

Contribuições são bem-vindas! Áreas para melhoria:

- Novos tipos de localizadores
- Suporte a mais tipos de elementos
- Melhorias na detecção automática
- Novos exemplos de configuração
- Documentação adicional

---

**Desenvolvido para fins educacionais e de automação legítima** 🎓🤖
