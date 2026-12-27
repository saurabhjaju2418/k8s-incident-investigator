FROM python:3.12-slim
WORKDIR /app
COPY app.py engine.py ./
COPY static ./static
COPY skills ./skills
ENV PORT=8091 K8S_INVESTIGATOR_DB=/app/data/memory.db
EXPOSE 8091
CMD ["python3", "app.py"]
