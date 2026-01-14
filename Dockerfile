FROM python:3.9-slim

WORKDIR /code

# Install dependencies sistem
RUN apt-get update && apt-get install -y \
    build-essential \
    gcc \
    g++ \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements dan install
COPY ./requirements.txt /code/requirements.txt
RUN pip install --no-cache-dir --upgrade -r /code/requirements.txt

# Copy folder 'app' dan 'models'
# Perhatikan: struktur folder di dalam container akan sama dengan di laptop
COPY ./app /code/app
COPY ./models /code/models

# Setup User Permission (Wajib untuk Hugging Face)
RUN useradd -m -u 1000 user
USER user
ENV HOME=/home/user \
    PATH=/home/user/.local/bin:$PATH

EXPOSE 7860

# Perintah menjalankan aplikasi modular
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "7860"]