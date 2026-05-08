FROM python:3.10-slim

WORKDIR /app

# Copy project files
COPY . /app

# Create required folders inside container
RUN mkdir -p /input/logs /output

# Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Run inference script
CMD ["python", "inference.py"]
