"# CRUD_BD" 

🍦 Sistema de Gestão para Sorveteria
Sistema completo para gerenciamento de sorveteria desenvolvido em Django, permitindo o controle de produtos, ingredientes e estoques de forma eficiente.

📋 Funcionalidades
🎯 Módulos Principais
🏷️ Picolés: Cadastro e gerenciamento completo de picolés

👅 Sabores: Controle de sabores disponíveis

📦 Tipos: Classificação de tipos de produtos

🥛 Ingredientes: Gestão de ingredientes e composições

📊 Estoque: Controle de estoque para picolés e ingredientes

✨ Características
✅ CRUD Completo para todas as entidades

✅ Relação entre Picolés e Ingredientes com quantidades

✅ Sistema de Estoque Automático com alertas

✅ Interface Responsiva com Bootstrap

✅ Filtros e Buscas avançadas

✅ Gestão de Status (ativo/inativo)

🚀 Como Executar o Projeto
Pré-requisitos
Python 3.8+

Django 5.2+

Virtualenv (recomendado)

Instalação
Clone o repositório

bash
git clone <url-do-repositorio>
cd sorveteria
Crie um ambiente virtual

bash
python -m venv .venv
source .venv/bin/activate  # Linux/Mac
# ou
.venv\Scripts\activate  # Windows
Instale as dependências

bash
pip install django
Execute as migrações

bash
python manage.py makemigrations
python manage.py migrate
Crie um superusuário (opcional)

bash
python manage.py createsuperuser
Execute o servidor

bash
python manage.py runserver
Acesse o sistema

text
http://127.0.0.1:8000/
🏗️ Estrutura do Projeto
text
sorveteria/
├── produtos/           # App de gerenciamento de picolés
├── ingredientes/       # App de gerenciamento de ingredientes  
├── estoque/           # App de controle de estoque
├── templates/         # Templates HTML
└── sorveteria/        # Configurações do projeto
📊 Fluxo de Trabalho Recomendado
Cadastrar Tipos e Sabores → Configure a base do catálogo

Cadastrar Ingredientes → Adicione todos os ingredientes disponíveis

Criar Picolés → Cadastre os picolés e associe os ingredientes

Gerenciar Estoque → Acompanhe e ajuste os níveis de estoque

🎨 Interface
Página Inicial
https://via.placeholder.com/800x400/007bff/ffffff?text=Dashboard+Sorveteria

A página inicial oferece acesso rápido a todos os módulos através de cards organizados:

🍦 Picolés: Cadastro e listagem de picolés

👅 Sabores: Gestão de sabores disponíveis

📦 Tipos: Categorização de produtos

🥛 Ingredientes: Controle de ingredientes

📊 Estoque: Monitoramento de estoques

Funcionalidades por Módulo
🍦 Picolés
Cadastro com nome, preço, tipo e sabor

Associação com ingredientes e quantidades

Controle de status (ativo/inativo)

🥛 Ingredientes
Cadastro simplificado (nome, descrição, status)

Integração automática com sistema de estoque

Relacionamento com picolés

📊 Estoque
Visualização em tempo real

Alertas de estoque baixo

Ajustes manuais de quantidade

Controle de estoque mínimo

🔧 Tecnologias Utilizadas
Backend: Django 5.2+

Frontend: Bootstrap 5.1+

Database: SQLite (desenvolvimento)

Templates: Django Template Language

📝 Licença
Este projeto é para fins educacionais e de demonstração.
