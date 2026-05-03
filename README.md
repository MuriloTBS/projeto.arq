# TechShop - E-Commerce com Django

Sistema de e-commerce completo desenvolvido com Django e padrões de projeto, agora em uma aplicação web com interface intuitiva.

## 🎯 Características

- ✅ **Backend Django** com REST API
- ✅ **Frontend HTML/CSS/JavaScript** responsivo e intuitivo
- ✅ **Docker e Docker Compose** para containerização
- ✅ **PostgreSQL** como banco de dados
- ✅ **Admin Django** para gerenciamento
- ✅ **Padrões de Projeto**:
  - Singleton: Gerenciador de configurações
  - Factory: Criação de pedidos
  - Observer: Notificações
  - Strategy: Cálculo de frete

## 🚀 Quick Start

### Com Docker

```bash
# Clone o repositório
cd Caudeprojeto

# Inicie os containers
docker-compose up -d

# Acesse a aplicação
http://localhost:8000

# Admin (usuário: admin, senha: admin)
http://localhost:8000/admin/
```

### Desenvolvimento Local

```bash
# Ative o ambiente virtual
source venv/bin/activate

# Instale as dependências
pip install -r requirements.txt

# Execute as migrações
python manage.py migrate

# Crie um superusuário
python manage.py createsuperuser

# Inicie o servidor
python manage.py runserver
```

## 📁 Estrutura do Projeto

```
.
├── config/              # Configurações Django
│   ├── settings.py      # Configurações gerais
│   ├── urls.py          # URLs da aplicação
│   └── wsgi.py          # WSGI para produção
├── store/               # App principal
│   ├── models.py        # Modelos (Product, Order, etc)
│   ├── views.py         # Views e API ViewSets
│   ├── serializers.py   # Serializers DRF
│   ├── urls.py          # URLs da app
│   ├── admin.py         # Admin customizado
│   ├── templates/       # Templates HTML
│   │   ├── base.html
│   │   ├── home.html
│   │   ├── products.html
│   │   ├── product_detail.html
│   │   ├── orders.html
│   │   ├── order_detail.html
│   │   └── checkout.html
│   └── static/          # Arquivos estáticos
│       ├── css/style.css
│       └── js/script.js
├── media/               # Mídia uploads
├── Dockerfile           # Docker image
├── docker-compose.yml   # Compose configuration
├── requirements.txt     # Dependências Python
└── manage.py            # Django management
```

## 🎨 Funcionalidades

### Para Clientes
- 🛍️ Listar produtos
- 📦 Ver detalhes de produtos
- 🛒 Carrinho de compras (localStorage)
- 💳 Checkout com múltiplas opções de frete
- 📋 Histórico de pedidos
- 👁️ Acompanhamento de pedidos

### Para Administradores
- 📊 Dashboard com estatísticas
- 📝 Gerenciar produtos (CRUD)
- 👥 Gerenciar clientes
- 🚚 Gerenciar pedidos e status
- 📧 Notificações automáticas
- 🔧 Admin customizado

## 🔌 API REST

### Endpoints Disponíveis

```
GET    /api/products/              # Listar produtos
POST   /api/products/              # Criar produto
GET    /api/products/{id}/         # Detalhes do produto
PUT    /api/products/{id}/         # Atualizar produto
DELETE /api/products/{id}/         # Deletar produto

GET    /api/orders/                # Listar pedidos
POST   /api/orders/create_order/   # Criar novo pedido
GET    /api/orders/{id}/           # Detalhes do pedido
POST   /api/orders/{id}/update_status/  # Atualizar status

GET    /api/customers/             # Listar clientes
POST   /api/customers/             # Criar cliente

GET    /api/notifications/         # Listar notificações
```

## 🗄️ Modelos de Dados

### Product
- Nome, descrição, preço
- Tipo (Físico/Digital)
- Estoque
- Imagem

### Customer
- Nome, email, telefone
- Endereço

### Order
- Número do pedido
- Cliente
- Status (Pendente, Confirmado, Enviado, Entregue, Cancelado)
- Método de entrega
- Cálculos de subtotal, imposto, frete e total

### OrderItem
- Produto
- Quantidade
- Preço
- Subtotal

### Notification
- Tipo (Email, SMS, Sistema)
- Status
- Destinatário
- Data

## 🔐 Segurança

- CSRF Protection ativado
- SQL Injection prevention (ORM Django)
- XSS Protection
- Autenticação e Autorização
- Validação de dados

## 📦 Dependências

- Django 6.0.4
- Django REST Framework 3.17.1
- PostgreSQL 15
- Gunicorn 23.0.0
- Pillow (para imagens)

## 🤝 Contribuições

Contribuições são bem-vindas! Faça um fork do projeto e envie um pull request.

## 📄 Licença

Este projeto é de código aberto e está disponível sob a MIT License.

## ✉️ Suporte

Para suporte, abra uma issue no repositório.

---

**Desenvolvido com ❤️ usando Django e Padrões de Projeto**
