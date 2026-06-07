FROM python:3.11-slim

# Set working directory
WORKDIR /app

# Install system dependencies needed for compiling ML libraries
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    libpq-dev \
    gcc \
    && rm -rf /var/lib/apt/lists/*

# Copy backend codebase
COPY . .

# We simulate a production requirements installation here.
# Since we used a raw virtualenv, we will manually install the required packages.
RUN pip install --no-cache-dir \
    fastapi uvicorn pydantic pydantic-settings sqlalchemy psycopg2-binary alembic \
    python-jose passlib bcrypt python-multipart email-validator \
    scikit-learn pandas

# Expose port
EXPOSE 8000

# Start FastAPI server
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
