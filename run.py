from src import app

if __name__ == "__main__":
    print("Iniciando Sistema de Empréstimo de Ferramentas...")
    from database import Database

    db = Database()
    print("API rodando em: http://localhost:5000")
    app.run(debug=True, port=5000)
