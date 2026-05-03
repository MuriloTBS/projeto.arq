from django.shortcuts import render, get_object_or_404
from django.views.decorators.http import require_http_methods
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import Product, Customer, Order, OrderItem, Notification
from .serializers import (
    ProductSerializer, CustomerSerializer, OrderDetailSerializer, 
    OrderListSerializer, NotificationSerializer
)
import json
from decimal import Decimal
import uuid


def home(request):
    """Página inicial com dashboard"""
    products = Product.objects.all()[:8]
    orders_count = Order.objects.count()
    customers_count = Customer.objects.count()
    total_revenue = sum(o.total for o in Order.objects.filter(status='delivered'))
    
    context = {
        'products': products,
        'orders_count': orders_count,
        'customers_count': customers_count,
        'total_revenue': total_revenue,
    }
    return render(request, 'home.html', context)


def products(request):
    """Lista de produtos"""
    products = Product.objects.all()
    return render(request, 'products.html', {'products': products})


def product_detail(request, pk):
    """Detalhes do produto"""
    product = get_object_or_404(Product, pk=pk)
    return render(request, 'product_detail.html', {'product': product})


def orders(request):
    """Lista de pedidos"""
    orders = Order.objects.all().select_related('customer').prefetch_related('items')
    return render(request, 'orders.html', {'orders': orders})


def order_detail(request, pk):
    """Detalhes do pedido"""
    order = get_object_or_404(Order, pk=pk)
    return render(request, 'order_detail.html', {'order': order})


def checkout(request):
    """Página de checkout"""
    return render(request, 'checkout.html')


# API REST Views
class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer


class CustomerViewSet(viewsets.ModelViewSet):
    queryset = Customer.objects.all()
    serializer_class = CustomerSerializer


class OrderViewSet(viewsets.ModelViewSet):
    queryset = Order.objects.all().select_related('customer').prefetch_related('items')
    
    def get_serializer_class(self):
        if self.action == 'list':
            return OrderListSerializer
        return OrderDetailSerializer
    
    @action(detail=False, methods=['post'])
    def create_order(self, request):
        """Criar novo pedido"""
        try:
            data = request.data
            customer, created = Customer.objects.get_or_create(
                email=data['email'],
                defaults={
                    'name': data.get('name', ''),
                    'phone': data.get('phone', ''),
                    'address': data.get('address', ''),
                }
            )
            
            order = Order.objects.create(
                order_number=f"ORD-{uuid.uuid4().hex[:8].upper()}",
                customer=customer,
                shipping_method=data.get('shipping_method', 'pac'),
            )
            
            # Adicionar itens
            for item in data.get('items', []):
                product = Product.objects.get(id=item['product_id'])
                OrderItem.objects.create(
                    order=order,
                    product=product,
                    quantity=item['quantity'],
                )
            
            # Calcular custos
            order.subtotal = sum(i.subtotal for i in order.items.all())
            order.tax = order.subtotal * Decimal('0.12')
            
            # Frete
            if order.shipping_method == 'pac':
                order.shipping_cost = Decimal('0.00') if order.subtotal >= 250 else Decimal('15.00')
            elif order.shipping_method == 'sedex':
                order.shipping_cost = Decimal('0.00') if order.subtotal >= 250 else Decimal('35.00')
            else:  # digital
                order.shipping_cost = Decimal('0.00')
            
            order.total = order.subtotal + order.tax + order.shipping_cost
            order.save()
            
            # Criar notificações
            Notification.objects.create(
                order=order,
                notification_type='email',
                status='confirmed',
                recipient=customer.email
            )
            
            serializer = OrderDetailSerializer(order)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        except Exception as e:
            return Response({'error': str(e)}, status=status.HTTP_400_BAD_REQUEST)
    
    @action(detail=True, methods=['post'])
    def update_status(self, request, pk=None):
        """Atualizar status do pedido"""
        order = self.get_object()
        new_status = request.data.get('status')
        
        if new_status not in dict(Order.ORDER_STATUS_CHOICES):
            return Response({'error': 'Status inválido'}, status=status.HTTP_400_BAD_REQUEST)
        
        order.status = new_status
        order.save()
        
        # Criar notificação
        Notification.objects.create(
            order=order,
            notification_type='email',
            status=new_status,
            recipient=order.customer.email
        )
        
        serializer = OrderDetailSerializer(order)
        return Response(serializer.data)


class NotificationViewSet(viewsets.ModelViewSet):
    queryset = Notification.objects.all()
    serializer_class = NotificationSerializer
