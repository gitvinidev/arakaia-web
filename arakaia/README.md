# Arakaia – código do site

Esta pasta contém o projeto Django. A descrição completa, as instruções para rodar,
o roteiro de testes e as regras do sistema estão no [README principal](../README.md).

Resumo para rodar (dentro desta pasta):

```bash
python3 -m venv venv
source venv/bin/activate          # Windows: venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```
