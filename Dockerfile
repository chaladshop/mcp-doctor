FROM python:3.12-slim
WORKDIR /app
COPY mcp_doctor.py /app/
ENTRYPOINT ["python3", "/app/mcp_doctor.py", "mcp"]
