FROM python:3.11-slim

# Set working directory
WORKDIR /app

# Install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy app code
COPY . .

# Expose Cloud Run expected port
ENV PORT=8080

# Run with Gunicorn (production server)
CMD ["gunicorn", "-b", "0.0.0.0:8080", "main:app"]