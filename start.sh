#!/bin/bash

# Script de inicialização rápida para TechShop

echo "🚀 Iniciando TechShop Django..."
echo ""

# Ativar ambiente virtual
source venv/bin/activate

# Executar migrações
echo "📦 Executando migrações..."
python manage.py migrate > /dev/null 2>&1

# Coletar static files
echo "📁 Coletando arquivos estáticos..."
python manage.py collectstatic --noinput > /dev/null 2>&1

# Iniciar servidor
echo ""
echo "✅ Aplicação iniciada!"
echo ""
echo "🌐 URLs disponíveis:"
echo "   - Frontend: http://localhost:8000"
echo "   - Admin: http://localhost:8000/admin (admin/admin)"
echo "   - API: http://localhost:8000/api"
echo ""
echo "⏹️  Para parar o servidor, pressione CTRL+C"
echo ""

python manage.py runserver 0.0.0.0:8000
