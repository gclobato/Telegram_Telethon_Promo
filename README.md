# Telegram_Telethon_Promo

Bot desenvolvido em Python para monitorar mensagens em grupos do Telegram e enviar notificações quando palavras-chave ou produtos específicos forem encontrados.

## Funcionalidades

* Monitoramento de múltiplos grupos do Telegram.
* Busca por palavras-chave configuráveis.
* Envio automático de notificações para um chat privado.
* Suporte a grupos públicos e privados.
* Monitoramento em tempo real utilizando Telethon.

## Tecnologias Utilizadas

* Python 3.10+
* Telethon
* python-dotenv

## Pré-requisitos

* Python instalado.
* Conta Telegram.
* API ID e API Hash obtidos em https://my.telegram.org.
* Bot Token criado através do BotFather.

## Instalação

Clone o repositório:

```bash
git clone https://github.com/seu-usuario/telegram-product-monitor.git
cd telegram-product-monitor
```

Crie um ambiente virtual:

```bash
python -m venv venv
```

Ative o ambiente virtual:

### Windows

```bash
venv\Scripts\activate
```

### Linux/Mac

```bash
source venv/bin/activate
```

Instale as dependências:

```bash
pip install -r requirements.txt
```

## Configuração

Crie um arquivo `.env` na raiz do projeto:

```env
API_ID=12345678
API_HASH=seu_api_hash
BOT_TOKEN=123456789:ABCDEF...
MEU_CHAT_ID=123456789
```

### Obtendo o API_ID e API_HASH

1. Acesse https://my.telegram.org.
2. Faça login com seu número de telefone.
3. Clique em "API Development Tools".
4. Crie uma aplicação.
5. Copie o API ID e API Hash gerados.

### Obtendo o BOT_TOKEN

1. Abra o Telegram.
2. Procure por @BotFather.
3. Execute o comando:

```text
/newbot
```

4. Siga as instruções.
5. Copie o token fornecido.

### Obtendo o MEU_CHAT_ID

1. Envie uma mensagem para o seu bot.
2. Acesse:

```text
https://api.telegram.org/botSEU_TOKEN/getUpdates
```

3. Localize o campo:

```json
"chat": {
  "id": 123456789
}
```

4. Utilize esse valor como `MEU_CHAT_ID`.

## Configurando os Grupos Monitorados

No arquivo principal, configure a lista:

```python
GRUPOS_MONITORADOS = [
    "grupo_promocoes",
    -1001234567890
]
```

É possível utilizar:

* Username do grupo.
* ID numérico do grupo.

## Configurando os Produtos

Defina as palavras-chave desejadas:

```python
PRODUTOS = [
    "iphone",
    "notebook",
    "playstation 5",
    "tênis nike"
]
```

A busca não diferencia letras maiúsculas e minúsculas.

## Executando o Projeto

```bash
python main.py
```

Saída esperada:

```text
Monitor iniciado...
Conectado! Monitorando grupos...
```

## Exemplo de Notificação

```text
🔔 Produto encontrado: IPHONE

📢 Grupo: Promoções Brasil

💬 Mensagem:
iPhone 17 256GB por R$ 4.999,00

🔗 Ver no Telegram
```

## Estrutura do Projeto

```text
telegram-product-monitor/
│
├── main.py
├── .env
├── requirements.txt
└── README.md
```

## Dependências

Arquivo `requirements.txt`:

```txt
telethon
python-dotenv
```

## Observações

* O usuário precisa ter acesso aos grupos monitorados.
* Para grupos privados, a conta utilizada deve participar do grupo.
* O Telegram pode limitar algumas operações em contas recém-criadas.
* Recomenda-se utilizar ambiente virtual para gerenciamento das dependências.
