# Bot de Cadastro em E-commerce de Teste

## 📋 Descrição do Projeto

Este é um projeto educacional que demonstra como criar um bot de automação web usando Python e Selenium. O bot acessa uma página de registro de e-commerce de teste, gera dados de usuário falsos usando a biblioteca Faker, preenche o formulário automaticamente e finaliza o cadastro.

**Site Alvo:** `https://ecommerce-playground.lambdatest.io/index.php?route=account/register`

> ⚠️ **Importante:** Este é um site "sandbox" público, feito especificamente para desenvolvedores e testadores praticarem automação sem violar termos de serviço.

## 🚀 Instalação e Configuração

### Pré-requisitos

- Python 3.7 ou superior
- Google Chrome instalado no sistema

### Passo 1: Instalar Dependências

Abra o terminal (CMD, PowerShell ou Terminal) e execute:

```bash
pip install -r requirements.txt
```

Ou instale manualmente:

```bash
pip install selenium
pip install webdriver-manager
pip install Faker
```

### Passo 2: Executar o Bot

```bash
python bot_educacional.py
```

## 📚 Conceitos Educacionais

### 1. **Faker - Geração de Dados Realistas**
- Em vez de usar dados fixos como "teste@teste.com", o Faker cria dados novos e realistas a cada execução
- Fundamental em testes de software para simular usuários reais
- Configurado para gerar dados em português do Brasil (`pt_BR`)

### 2. **WebDriverWait - Esperas Explícitas**
- **Conceito mais importante** em automação web
- Substitui `time.sleep()` por esperas inteligentes
- O bot espera **até que uma condição seja verdadeira** (ex: campo estar visível)
- Torna o bot mais rápido e confiável

### 3. **Localizadores de Elementos**
- `By.ID`: Mais recomendado, pois IDs devem ser únicos
- `By.CSS_SELECTOR`: Para seletores mais complexos
- São as "coordenadas" que o bot usa para encontrar elementos na página

### 4. **Tratamento de Erros (try...finally)**
- Boa prática de programação
- Garante que o navegador seja fechado mesmo em caso de erro
- Evita janelas do navegador ficarem abertas

## 🔧 Funcionalidades do Bot

1. **Geração de Dados**: Cria dados realistas de usuário (nome, email, telefone, senha)
2. **Navegação Automática**: Abre o site de teste automaticamente
3. **Preenchimento de Formulário**: Preenche todos os campos necessários
4. **Interação com Elementos**: Clica em checkboxes e botões
5. **Verificação de Sucesso**: Confirma se o cadastro foi realizado
6. **Limpeza**: Fecha o navegador automaticamente

## 📁 Estrutura do Projeto

```
register-auto-bot/
├── bot_educacional.py    # Script principal do bot
├── requirements.txt      # Dependências do projeto
└── README.md            # Este arquivo
```

## 🎯 Como Funciona

1. O bot gera dados falsos usando a biblioteca Faker
2. Abre o Google Chrome automaticamente
3. Navega para a página de registro
4. Preenche o formulário com os dados gerados
5. Marca o checkbox de política de privacidade
6. Clica no botão "Continue"
7. Verifica se o cadastro foi bem-sucedido
8. Exibe os dados do usuário criado
9. Fecha o navegador após 5 segundos

## ⚠️ Observações Importantes

- Este é um projeto **educacional** para aprender automação web
- Use apenas em sites de teste ou com permissão explícita
- O site alvo é especificamente para testes e não viola termos de serviço
- Sempre respeite os termos de uso dos sites que você automatizar

## 🐛 Solução de Problemas

### Erro: "ChromeDriver not found"
- O webdriver-manager baixa automaticamente o ChromeDriver
- Certifique-se de ter o Google Chrome instalado

### Erro: "Element not found"
- Verifique se o site está acessível
- Os seletores podem ter mudado (IDs dos campos)

### Bot muito lento
- Ajuste o tempo de espera no `WebDriverWait(driver, 10)`
- Reduza o `time.sleep(1)` se necessário

## 📖 Aprendizado Adicional

Este projeto demonstra conceitos fundamentais de:
- Automação web com Selenium
- Geração de dados de teste
- Tratamento de erros em Python
- Boas práticas de programação
- Interação com elementos web

## 🤝 Contribuições

Este é um projeto educacional. Sinta-se livre para:
- Adicionar novos recursos
- Melhorar a documentação
- Corrigir bugs
- Sugerir melhorias

---

**Desenvolvido para fins educacionais** 🎓
