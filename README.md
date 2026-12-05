# 🍰 Doce Encanto

Sistema web de catálogo e pedidos para uma confeitaria, desenvolvido com Python e Django.

O **Doce Encanto** é um projeto que busca facilitar a divulgação de produtos e o recebimento de pedidos de uma confeitaria, oferecendo aos clientes uma experiência simples e agradável.

A aplicação permite visualizar produtos disponíveis, montar um carrinho de compras e solicitar encomendas personalizadas pelo WhatsApp.

## ✨ Funcionalidades

### 🛍️ Catálogo de produtos
- Página inicial com produtos em destaque.
- Listagem de produtos disponíveis.
- Página individual com detalhes do produto.
- Exibição de imagens, descrições e preços.

### 🛒 Carrinho de compras
- Adicionar produtos ao carrinho.
- Aumentar e diminuir quantidades.
- Remover produtos individualmente.
- Limpar o carrinho.
- Calcular subtotais e valor total.
- Armazenamento temporário do carrinho utilizando sessões do Django.

### 🎂 Encomendas personalizadas
- Formulário para solicitar doces personalizados.
- Informações de contato do cliente.
- Seleção do tipo de doce.
- Descrição e quantidade desejada.
- Escolha da data desejada.
- Envio opcional de imagem de referência.
- Preparação de mensagem para WhatsApp com os dados da encomenda.

### 📱 Contato
- Página institucional com apresentação da confeitaria.
- Espaços para links do Instagram e WhatsApp.

### ⚙️ Administração
- Utilização do Django Admin para gerenciamento de produtos e categorias.

## 🛠️ Tecnologias utilizadas

- **Python** — linguagem de programação.
- **Django** — framework web.
- **SQLite** — banco de dados.
- **HTML5** — estrutura das páginas.
- **CSS3** — estilização.
- **Bootstrap 5.3.8** — componentes e responsividade.
- **Bootstrap Icons** — ícones da interface.

## 📂 Estrutura do projeto

```text
doce_encanto/
│
├── apps/
│   ├── produtos/
│   ├── pedidos/
│   └── clientes/
│
├── config/
│
├── templates/
│   ├── produtos/
│   ├── pedidos/
│   ├── home.html
│   ├── contato.html
│   └── base.html
│
├── static/
│   └── css/
│       └── style.css
│
├── media/
│   └── referencias_encomendas/
│
├── manage.py
└── requirements.txt
```

## 🚀 Como executar o projeto

### 1. Clone o repositório

```bash
git clone URL_DO_REPOSITORIO
```

### 2. Entre na pasta

```bash
cd doce_encanto
```

### 3. Crie um ambiente virtual

```bash
python -m venv venv
```

### 4. Ative o ambiente virtual

Windows:

```bash
venv\Scripts\activate
```

Linux/macOS:

```bash
source venv/bin/activate
```

### 5. Instale as dependências

```bash
pip install -r requirements.txt
```

### 6. Configure as variáveis de ambiente

Crie um arquivo `.env` na raiz do projeto e configure as variáveis necessárias, incluindo a `SECRET_KEY` e o modo `DEBUG`.

### 7. Execute as migrações

```bash
python manage.py migrate
```

### 8. Crie um superusuário

```bash
python manage.py createsuperuser
```

### 9. Inicie o servidor

```bash
python manage.py runserver
```

Acesse a aplicação em:

http://127.0.0.1:8000/

O painel administrativo estará disponível em:

http://127.0.0.1:8000/admin/

## 📌 Observações

- O projeto utiliza sessões para manter temporariamente os produtos adicionados ao carrinho.
- A finalização do pedido prepara uma mensagem para o WhatsApp; o cliente precisa confirmar o envio diretamente no aplicativo.
- Não existe pagamento online integrado nesta versão.
- A disponibilidade, entrega e pagamento dos pedidos são combinados diretamente com a confeitaria.
- O armazenamento e a exclusão automática das imagens de referência ainda precisam de configuração para produção.

## 🎯 Objetivo do projeto

Este projeto foi desenvolvido com o objetivo de aplicar conhecimentos de desenvolvimento web utilizando Python e Django, trabalhando com modelos, relacionamentos entre tabelas, formulários, sessões, templates, arquivos estáticos e integração com links externos.

Também representa uma oportunidade de desenvolver uma solução prática para uma necessidade real de uma pequena confeitaria.

---

**Desenvolvido por Ruan Félix**

GitHub: [RuanFelixcode](https://github.com/RuanFelixcode)