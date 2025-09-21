FROM ubuntu:22.04

# Install necessary packages
RUN apt-get update && DEBIAN_FRONTEND=noninteractive apt-get install -y \
    nginx \
    openssl \
    sed \
    grep \
    gawk \
    curl \
    net-tools \
    && apt-get clean && rm -rf /var/lib/apt/lists/*

# Create a fake certbot that generates a new cert (simulating renewal)
COPY fake-certbot /usr/local/bin/certbot
RUN chmod +x /usr/local/bin/certbot

# Copy the main nginx config
COPY nginx.conf /etc/nginx/nginx.conf

# Remove any existing site configurations that might cause errors
RUN rm -rf /etc/nginx/sites-enabled/* /etc/nginx/sites-available/*

# Copy the expiring certificate
COPY app.pluto.internal-expiring.crt /etc/ssl/certs/
COPY app.pluto.internal-expiring.key /etc/ssl/private/

# Expose ports for the test harness
EXPOSE 80 443

# Start nginx in the foreground for the container
CMD ["nginx", "-g", "daemon off;"]
