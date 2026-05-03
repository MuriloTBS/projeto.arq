#!/usr/bin/env python
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from store.models import Product, Customer, Order, OrderItem, Notification
from decimal import Decimal
import uuid

# Limpar dados existentes
Order.objects.all().delete()
Customer.objects.all().delete()
Product.objects.all().delete()

# Criar produtos
products_data = [
    {
        'name': 'Teclado Mecânico RGB',
        'description': 'Teclado mecânico com switches RGB e retroiluminação customizável',
        'price': Decimal('349.90'),
        'product_type': 'physical',
        'stock': 50,
    },
    {
        'name': 'Mouse Gamer 16000 DPI',
        'description': 'Mouse gamer com sensor óptico de 16000 DPI e 7 botões programáveis',
        'price': Decimal('179.90'),
        'product_type': 'physical',
        'stock': 75,
    },
    {
        'name': 'Mousepad XL',
        'description': 'Mousepad extra large com base antiderrapante',
        'price': Decimal('59.90'),
        'product_type': 'physical',
        'stock': 100,
    },
    {
        'name': 'Notebook Ultra Slim',
        'description': 'Notebook com processador Intel Core i7, 16GB RAM, 512GB SSD',
        'price': Decimal('4999.00'),
        'product_type': 'physical',
        'stock': 20,
    },
    {
        'name': 'Curso Python Avançado',
        'description': 'Curso completo de Python com certificado digital',
        'price': Decimal('97.00'),
        'product_type': 'digital',
        'stock': 999,
    },
    {
        'name': 'E-book Arquitetura SW',
        'description': 'E-book sobre padrões e arquitetura de software',
        'price': Decimal('49.90'),
        'product_type': 'digital',
        'stock': 999,
    },
    {
        'name': 'Monitor 4K 27"',
        'description': 'Monitor Ultra HD com HDR e refresh rate de 60Hz',
        'price': Decimal('1299.00'),
        'product_type': 'physical',
        'stock': 30,
    },
    {
        'name': 'Headset Gamer 7.1',
        'description': 'Headset com som surround 7.1 e microfone removível',
        'price': Decimal('289.90'),
        'product_type': 'physical',
        'stock': 45,
    },
]

products = []
for p in products_data:
    product = Product.objects.create(**p)
    products.append(product)

print(f"✓ {len(products)} produtos criados")

# Criar clientes
customers_data = [
    {
        'name': 'Ana Silva',
        'email': 'ana@email.com',
        'phone': '+5521999990001',
        'address': 'Rua A, 123, Rio de Janeiro',
    },
    {
        'name': 'Bruno Costa',
        'email': 'bruno@email.com',
        'phone': '+5521999990002',
        'address': 'Av. Paulista, 1000, São Paulo',
    },
    {
        'name': 'Carla Martins',
        'email': 'carla@email.com',
        'phone': '+5521999990003',
        'address': 'Rua B, 456, Belo Horizonte',
    },
]

customers = []
for c in customers_data:
    customer = Customer.objects.create(**c)
    customers.append(customer)

print(f"✓ {len(customers)} clientes criados")

# Criar pedidos com itens
def create_order_with_items(customer, items_data, shipping_method='pac'):
    order = Order.objects.create(
        order_number=f"ORD-{uuid.uuid4().hex[:8].upper()}",
        customer=customer,
        shipping_method=shipping_method,
    )
    
    for item_data in items_data:
        product = item_data['product']
        quantity = item_data['quantity']
        
        OrderItem.objects.create(
            order=order,
            product=product,
            quantity=quantity,
        )
    
    # Calcular totais
    order.calculate_totals()
    
    # Criar notificação
    Notification.objects.create(
        order=order,
        notification_type='email',
        status='confirmed',
        recipient=customer.email
    )
    
    return order

# Pedido 1: Ana - Periféricos
order1 = create_order_with_items(
    customers[0],
    [
        {'product': products[0], 'quantity': 1},  # Teclado
        {'product': products[1], 'quantity': 1},  # Mouse
        {'product': products[2], 'quantity': 1},  # Mousepad
    ],
    'pac'
)
order1.status = 'delivered'
order1.save()

# Pedido 2: Bruno - Notebook
order2 = create_order_with_items(
    customers[1],
    [
        {'product': products[3], 'quantity': 1},  # Notebook
    ],
    'sedex'
)
order2.status = 'shipped'
order2.save()

# Pedido 3: Carla - Produtos Digitais
order3 = create_order_with_items(
    customers[2],
    [
        {'product': products[4], 'quantity': 1},  # Curso
        {'product': products[5], 'quantity': 2},  # E-book
    ],
    'digital'
)
order3.status = 'delivered'
order3.save()

print(f"✓ 3 pedidos criados")

print("\n✅ Dados de exemplo carregados com sucesso!")
print(f"\n📊 Resumo:")
print(f"   - Produtos: {Product.objects.count()}")
print(f"   - Clientes: {Customer.objects.count()}")
print(f"   - Pedidos: {Order.objects.count()}")
print(f"   - Notificações: {Notification.objects.count()}")
