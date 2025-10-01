# 🚀 Início Rápido - Bot Universal de Cadastro

## ⚡ Instalação em 3 Passos

### 1. Instalar Dependências
```bash
pip install -r requirements.txt
```

### 2. Executar Instalação Automática
```bash
python setup.py
```

### 3. Testar o Bot
```bash
python teste_bot.py
```

## 🎯 Uso Básico

### Bot Padrão (Site de Teste)
```bash
python bot_universal.py
```

### Bot com Configuração Personalizada
```bash
python bot_universal.py --config config_exemplos/amazon.json
```

### Bot em Modo Headless (Sem Interface)
```bash
python bot_universal.py --headless
```

## 🔍 Para Novos Sites

### 1. Detectar Campos Automaticamente
```bash
python detector_campos.py https://seusite.com/registro
```

### 2. Usar Configuração Detectada
```bash
python bot_universal.py --config config_detectado.json
```

## 📁 Arquivos Principais

- `bot_universal.py` - Bot principal (versão avançada)
- `bot_educacional.py` - Bot original (educacional)
- `detector_campos.py` - Detector automático de campos
- `config.json` - Configuração padrão
- `config_exemplos/` - Configurações para sites populares

## 🆘 Problemas Comuns

### Python não encontrado
- Instale Python 3.7+ do site oficial
- Adicione ao PATH do sistema

### Chrome não encontrado
- Instale Google Chrome
- O webdriver-manager baixa automaticamente o driver

### Erro de permissão
- Execute como administrador se necessário
- Verifique firewall/antivírus

## 📚 Documentação Completa

- `README.md` - Documentação básica
- `README_AVANCADO.md` - Documentação completa
- `exemplo_uso.py` - Exemplos práticos

## ⚠️ Importante

- Use apenas em sites de teste ou com permissão
- Respeite os termos de uso dos sites
- Para fins educacionais e automação legítima

---

**Pronto para usar! 🎉**
