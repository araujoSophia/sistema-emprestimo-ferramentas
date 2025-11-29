# 🛠️ Sistema de Gerenciamento de Empréstimos de Ferramentas

Sistema completo para controle de empréstimos de ferramentas desenvolvido em Python com interface gráfica PyQt5 e backend Flask.

## 📋 Sobre o Projeto

Sistema desenvolvido para um projeto acadêmico com o objetivo de demonstrar conceitos de programação orientada a objetos, arquitetura de software e desenvolvimento full-stack. 
Permite o gerenciamento completo de:
- **Ferramentas** - Cadastro e controle de disponibilidade
- **Funcionários** - Cadastro de usuários do sistema  
- **Empréstimos** - Registro e controle de empréstimos ativos
- **Devoluções** - Histórico e gestão de devoluções

## ⚙️ Tecnologias Utilizadas

### Backend
- **Python 3.x** - Linguagem principal
- **Flask** - Framework web
- **Flask-RESTful** - API REST
- **SQLAlchemy** - ORM database
- **SQLite** - Banco de dados

### Frontend
- **PyQt5** - Interface gráfica
- **QSS** - Estilização das interfaces

## 📊 Funcionalidades

### 🔧 Gerenciamento de Ferramentas
- ✅ **Cadastro de novas ferramentas**
- ✅ **Edição e exclusão** 
- ✅ **Controle de quantidade e disponibilidade**
- ✅ **Validação de dados** (nome obrigatório, quantidade positiva)

### 👥 Gerenciamento de Funcionários
- ✅ **Cadastro com matrícula única**
- ✅ **Edição e exclusão**
- ✅ **Validação de dados obrigatórios**

### 📋 Gerenciamento de Empréstimos
- ✅ **Registro de novos empréstimos**
- ✅ **Edição de data de devolução prevista**
- ✅ **Devolução de ferramentas**
- ✅ **Impedir empréstimo de ferramenta já emprestada**

### 🔄 Histórico de Devoluções
- ✅ **Visualização de empréstimos finalizados**
- ✅ **Estatísticas de devoluções**
- ✅ **Controle de prazos e atrasos**

## 🎯 Regras de Negócio Implementadas

- ❌ **Não permite** empréstimo de ferramenta já emprestada
- ❌ **Não permite** devolução sem empréstimo ativo  
- ❌ **Não permite** cadastro de ferramentas sem nome ou com quantidade negativa
- ❌ **Não permite** exclusão de ferramentas/funcionários com empréstimos ativos
- ✅ **Valida** data de devolução prevista (deve ser futura)

