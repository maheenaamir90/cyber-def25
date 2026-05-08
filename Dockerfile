# Base image
FROM python:3.10-slim

# Set working directory
WORKDIR /app

# Copy files
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY model.pkl .
COPY inference.py .

# Create input/output directories
RUN mkdir -p /input/logs /output

# Default command
CMD ["python", "inference.py"]
