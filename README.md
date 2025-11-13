# Site de Propostas Comerciais (Flask)

Projeto pronto para rodar localmente.

## Como executar
1. Crie um ambiente virtual (recomendado) e instale dependências:
   ```
   python -m venv venv
   source venv/bin/activate  # ou venv\Scripts\activate no Windows
   pip install -r requirements.txt
   ```
2. Execute:
   ```
   export FLASK_APP=app.py
   export FLASK_ENV=development
   flask run
   ```
   Ou apenas: `python app.py`
3. Acesse `http://127.0.0.1:5000`

## Contas de exemplo (seed)
- Empresa: empresa@example.com / senha
- Usuário: user@example.com / senha
