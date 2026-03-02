# entrypoint.sh
#!/bin/bash
set -e

find /app/alembic/versions -name "*.py" -not -name "__init__.py" -delete

alembic revision --autogenerate -m "Auto-generated"
alembic upgrade head

exec python3 -m uvicorn main:app --host 0.0.0.0 --port 8000 --reload