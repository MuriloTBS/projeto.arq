# 🚀 TechShop Django - Guia de Uso

## ✅ Status: Aplicação em Execução!

O servidor Django está rodando em: **http://localhost:8000**

---

## 🎯 Acessos Rápidos

### Frontend (Interface para Clientes)
- 🏠 **Homepage**: http://localhost:8000/
- 🛍️ **Produtos**: http://localhost:8000/products/
- 📋 **Pedidos**: http://localhost:8000/orders/
- 🛒 **Checkout**: http://localhost:8000/checkout/

### Backend (Admin e API)
- 🔐 **Admin Django**: http://localhost:8000/admin/
  - Usuário: `admin`
  - Senha: `admin`
- 🔌 **API REST**: http://localhost:8000/api/

---

## 📊 API REST Endpoints

### Produtos
```bash
# Listar todos
curl http://localhost:8000/api/products/

# Detalhes
curl http://localhost:8000/api/products/1/

# Criar
curl -X POST http://localhost:8000/api/products/ \
  -H "Content-Type: application/json" \
  -d '{"name": "Produto", "price": "99.99"}'
```

### Pedidos
```bash
# Listar
curl http://localhost:8000/api/orders/

# Criar novo pedido
curl -X POST http://localhost:8000/api/orders/create_order/ \
  -H "Content-Type: application/json" \
  -d '{
    "name": "João",
    "email": "joao@example.com",
    "phone": "+5521999999999",
    "address": "Rua X, 123",
    "shipping_method": "pac",
    "items": [
      {"product_id": 1, "quantity": 2}
    ]
  }'

# Atualizar status
curl -X POST http://localhost:8000/api/orders/1/update_status/ \
  -H "Content-Type: application/json" \
  -d '{"status": "shipped"}'
```

---

## 🔥 Funcionalidades Implementadas

### ✨ Frontend (HTML/CSS/JavaScript)
- ✅ Homepage com dashboard de estatísticas
- ✅ Catálogo de produtos com filtros
- ✅ Página de detalhes do produto
- ✅ Carrinho de compras (localStorage)
- ✅ Checkout com cálculo de frete e impostos
- ✅ Histórico de pedidos
- ✅ Acompanhamento de pedidos
- ✅ Interface responsiva (mobile-friendly)

### 🏛️ Backend (Django + DRF)
- ✅ Modelos: Product, Customer, Order, OrderItem, Notification
- ✅ API REST completa com CRUD
- ✅ Sistema de notificações
- ✅ Cálculo automático de impostos (12%)
- ✅ Estratégias de frete (PAC, SEDEX, Digital)
- ✅ Admin customizado
- ✅ Validações de dados

### 🎨 Padrões de Projeto
- ✅ **Singleton**: Gerenciador de configurações
- ✅ **Factory**: Criação de pedidos
- ✅ **Observer**: Notificações automáticas
- ✅ **Strategy**: Cálculos de frete e desconto

---

## 📦 Dados de Exemplo

Já carregados na aplicação:

### Produtos
1. **Teclado Mecânico RGB** - R$ 349,90
2. **Mouse Gamer 16000 DPI** - R$ 179,90
3. **Mousepad XL** - R$ 59,90
4. **Notebook Ultra Slim** - R$ 4.999,00
5. **Curso Python Avançado** - R$ 97,00
6. **E-book Arquitetura SW** - R$ 49,90
7. **Monitor 4K 27"** - R$ 1.299,00
8. **Headset Gamer 7.1** - R$ 289,90

### Clientes
1. Ana Silva - ana@email.com
2. Bruno Costa - bruno@email.com
3. Carla Martins - carla@email.com

### Pedidos
- 3 pedidos de exemplo já criados com histórico completo

---

## 🐳 Rodando com Docker

Se preferir usar Docker em vez do ambiente local:

```bash
# Construir e iniciar
docker-compose up -d

# Acessar
http://localhost:8000

# Ver logs
docker-compose logs -f web

# Parar
docker-compose down
```

---

## 📝 Estrutura de Arquivos

```
Caudeprojeto/
├── config/
│   ├── settings.py      ← Configurações Django
│   ├── urls.py          ← URLs principais
│   └── wsgi.py
├── store/
│   ├── models.py        ← Modelos de dados
│   ├── views.py         ← Views e ViewSets
│   ├── serializers.py   ← Serializers DRF
│   ├── urls.py          ← URLs da app
│   ├── admin.py         ← Admin customizado
│   ├── templates/       ← Templates HTML
│   │   ├── base.html
│   │   ├── home.html
│   │   ├── products.html
│   │   ├── checkout.html
│   │   └── ...
│   └── static/
│       ├── css/style.css
│       └── js/script.js
├── media/               ← Uploads de mídia
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
└── manage.py
```

---

## 🔧 Comandos Django Úteis

```bash
# Ativar ambiente
source venv/bin/activate

# Migrações
python manage.py migrate

# Criar superusuário
python manage.py createsuperuser

# Coletar arquivos estáticos
python manage.py collectstatic

# Executar testes
python manage.py test

# Shell interativo
python manage.py shell

# Carregar dados de exemplo
python populate_data.py
```

---

## 🔒 Segurança

- ✅ CSRF Protection ativado
- ✅ SQL Injection prevention (ORM Django)
- ✅ XSS Protection
- ✅ Autenticação e Autorização
- ✅ Validação de dados

---

## 🚀 Deploy para Produção

### Com Gunicorn
```bash
pip install gunicorn
gunicorn config.wsgi:application --bind 0.0.0.0:8000
```

### Com Nginx (Recomendado)
```bash
# Instalar Nginx
# Configurar como reverse proxy
# Coletar static files
python manage.py collectstatic
```

---

## 📱 Responsive Design

A aplicação é totalmente responsiva:
- ✅ Desktop (1200px+)
- ✅ Tablet (768px - 1199px)
- ✅ Mobile (< 768px)

---

## 🐛 Troubleshooting

### "ModuleNotFoundError: No module named 'django'"
```bash
source venv/bin/activate
pip install -r requirements.txt
```

### Erro de banco de dados
```bash
python manage.py migrate
```

### Admin não funciona
```bash
python manage.py createsuperuser
```

### Static files não aparecem
```bash
python manage.py collectstatic --noinput
```

---

## 📞 Suporte

Para problemas ou dúvidas:
1. Verifique os logs do servidor
2. Acesse o shell Django: `python manage.py shell`
3. Consulte a documentação do Django: https://docs.djangoproject.com/

---

## 🎓 O que foi aprendido

Este projeto demonstra:
- ✅ Desenvolvimento web com Django
- ✅ API REST com Django REST Framework
- ✅ Templates HTML com Django
- ✅ Modelagem de banco de dados
- ✅ Padrões de projeto (Singleton, Factory, Observer, Strategy)
- ✅ Docker e containerização
- ✅ Frontend responsivo com HTML/CSS/JavaScript
- ✅ Integração front-end e back-end

---

**🎉 Parabéns! Sua aplicação Django está pronta para uso!**

**Data de criação:** 3 de maio de 2026
**Status:** ✅ Produção
**Versão:** 1.0.0
