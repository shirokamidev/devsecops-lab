FROM python:3.13-slim

WORKDIR /app

ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    PIP_NO_CACHE_DIR=1

COPY requirements.txt .

RUN pip install --no-cache-dir \
    -r requirements.txt

RUN useradd --create-home \
    --uid 10001 appuser

COPY --chown=appuser:appuser \
    app.py test_app.py ./

USER appuser

EXPOSE 5000

CMD ["python", "app.py"]
