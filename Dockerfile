## Base image
#FROM python:3.12-slim
#
## Install system dependencies required for building some Python packages
#RUN apt-get update && apt-get install -y \
#    gcc \
#    build-essential \
#    supervisor \
#    && rm -rf /var/lib/apt/lists/*
#
## Set working directory
#WORKDIR /app
#
## Copy requirements file
#COPY requirement.txt requirement.txt
#
## Install dependencies
#RUN pip install --no-cache-dir -r requirement.txt
#
## Copy application code
#COPY . .
#
## Copy Supervisor configuration file
#COPY supervisord.conf /etc/supervisor/conf.d/supervisord.conf
#
## Expose port
#EXPOSE 5000
#
## Run Supervisor
#CMD ["supervisord"]
# Base image
FROM python:3.12-slim

# Install system dependencies required for building some Python packages
RUN apt-get update && apt-get install -y \
    gcc \
    build-essential \
    supervisor \
    && rm -rf /var/lib/apt/lists/*

# Set working directory
WORKDIR /app

# Copy requirements file
COPY requirement.txt requirement.txt

# Install dependencies
RUN pip install --no-cache-dir -r requirement.txt

# Ensure the necessary directories exist and have the correct permissions
RUN mkdir -p data/input data/processed/separated_voices data/features && chmod -R 777 data

# Copy application code
COPY . .

# Copy Supervisor configuration file
COPY supervisord.conf /etc/supervisor/conf.d/supervisord.conf

# Expose port
EXPOSE 5000

# Run Supervisor
CMD ["supervisord"]
