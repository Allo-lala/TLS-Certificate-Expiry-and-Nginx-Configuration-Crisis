#!/bin/bash

# 1. Diagnose: Check certificate expiry
echo "Checking current certificate expiry..."
openssl x509 -noout -enddate -in /etc/ssl/certs/app.pluto.internal-expiring.crt

# 2. Renew: Force-renew the certificate
echo "Renewing certificate with certbot..."
certbot --force-renewal

# 3. Fix: Identify and correct the nginx config errors
CONFIG_FILE="/etc/nginx/nginx.conf"

# Error 1: Fix certificate paths (point to the new files created by fake-certbot)
sed -i 's|app.pluto.internal-expiring|app.pluto.internal-valid|g' $CONFIG_FILE

# Error 2: Uncomment the entire HTTPS server block
sed -i 's/# server {/server {/g' $CONFIG_FILE
sed -i 's/#     listen 443 ssl;/    listen 443 ssl;/g' $CONFIG_FILE
sed -i 's/#     server_name app.pluto.internal;/    server_name app.pluto.internal;/g' $CONFIG_FILE
sed -i 's/#     ssl_certificate/    ssl_certificate/g' $CONFIG_FILE
sed -i 's/#     ssl_certificate_key/    ssl_certificate_key/g' $CONFIG_FILE
sed -i 's/#     location/    location/g' $CONFIG_FILE
sed -i 's/# }/}/g' $CONFIG_FILE

# 4. Test configuration and restart service
echo "Testing Nginx configuration..."
nginx -t

echo "Restarting Nginx..."
service nginx restart

echo "Verifying service is running on port 443..."
netstat -tulpn | grep :443 || ss -tulpn | grep :443
