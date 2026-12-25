FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

RUN useradd --create-home --shell /bin/bash appuser
WORKDIR /app

COPY --chown=appuser:appuser log_analyzer.py adapters.py rules.py sample_logs.txt cisco_asa_sample.txt json_logs_sample.jsonl ./

USER appuser
EXPOSE 8000

CMD ["python", "log_analyzer.py", "--web", "--host", "0.0.0.0", "--port", "8000"]
