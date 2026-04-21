# Agentic Travel Recommendations API
FROM python:3.12-slim

# Set working directory
WORKDIR /app

# Set environment variables
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# Install dependencies
COPY config/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy source code
COPY src/ ./src/
COPY main.py .
COPY http_server.py .
COPY scripts/ ./scripts/

# Expose port (for FastAPI HTTP mode)
EXPOSE 8000

# Default run MCP Server (stdio mode)
CMD ["python", "main.py"]
