FROM python:3.12-slim
RUN pip install --no-cache-dir pytest==8.3.3
ENV PYTHONPATH=/workspace/task \
    PYTHONDONTWRITEBYTECODE=1
COPY task /workspace/task
WORKDIR /workspace/task
CMD ["sleep", "infinity"]
