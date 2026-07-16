# Pinned to a specific Python 3.12 slim digest for reproducibility
FROM python:3.12-slim@sha256:d86b4c74b936c438cd4cc3a9f7256b9a7c27ad68c7caf8c205e18d9845af0164

RUN pip install --no-cache-dir pytest==8.4.1 pytest-json-ctrf==0.3.5

# Standard Harbor working directory
WORKDIR /workspace

# Copy only the necessary input file, NOT the solution
COPY access.log /workspace/access.log
