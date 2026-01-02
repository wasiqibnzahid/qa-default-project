FROM python:3.11

# Set working directory
WORKDIR /usr/src/app

# Install system dependencies for Playwright and Allure
RUN apt-get update && apt-get install -y \
    wget \
    gnupg \
    unzip \
    openjdk-21-jre-headless \
    # Playwright/Chromium dependencies
    libnss3 \
    libnspr4 \
    libatk1.0-0 \
    libatk-bridge2.0-0 \
    libcups2 \
    libdrm2 \
    libdbus-1-3 \
    libxkbcommon0 \
    libxcomposite1 \
    libxdamage1 \
    libxfixes3 \
    libxrandr2 \
    libgbm1 \
    libasound2 \
    libpango-1.0-0 \
    libcairo2 \
    libatspi2.0-0 \
    fonts-liberation \
    fonts-unifont \
    && rm -rf /var/lib/apt/lists/*

# Install Allure CLI
RUN wget https://github.com/allure-framework/allure2/releases/download/2.24.1/allure-2.24.1.tgz \
    && tar -zxvf allure-2.24.1.tgz -C /opt/ \
    && rm allure-2.24.1.tgz \
    && ln -s /opt/allure-2.24.1/bin/allure /usr/local/bin/allure

# Copy requirements
COPY requirements.txt .

# Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Install Playwright browsers (Chromium)
RUN playwright install chromium

# Keep container running
CMD ["tail", "-f", "/dev/null"]
