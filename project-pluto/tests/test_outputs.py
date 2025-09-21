import pytest
import os
import subprocess

def test_certificate_was_renewed():
    """Test that the expiring certificate was replaced by the valid one."""
    expiring_cert_path = "/etc/ssl/certs/app.pluto.internal-expiring.crt"
    valid_cert_path = "/etc/ssl/certs/app.pluto.internal-valid.crt"

    assert not os.path.exists(expiring_cert_path), "The expiring certificate file was not replaced."
    assert os.path.exists(valid_cert_path), "The valid certificate file was not created."

def test_nginx_configuration_is_valid():
    """Test that the Nginx configuration has no syntax errors."""
    result = subprocess.run(["nginx", "-t"], capture_output=True, text=True)
    assert result.returncode == 0, f"Nginx configuration test failed: {result.stderr}"

def test_nginx_configuration_points_to_valid_cert():
    """Test that the Nginx config points to the renewed certificate."""
    with open("/etc/nginx/nginx.conf", 'r') as f:
        config_content = f.read()
    assert "ssl_certificate /etc/ssl/certs/app.pluto.internal-valid.crt" in config_content
    assert "app.pluto.internal-expiring" not in config_content

def test_nginx_is_running():
    """Test that Nginx is running and listening on port 443."""
    result = subprocess.run(["ss", "-tulpn"], capture_output=True, text=True)
    assert ":443" in result.stdout, "Nginx is not listening on port 443"

def test_https_server_block_uncommented():
    """Test that the HTTPS server block is no longer commented out."""
    with open("/etc/nginx/nginx.conf", 'r') as f:
        config_content = f.read()
    assert "listen 443 ssl" in config_content
    assert "# listen 443 ssl" not in config_content

def test_ssl_directives_uncommented():
    """Test that SSL certificate directives are no longer commented out."""
    with open("/etc/nginx/nginx.conf", 'r') as f:
        config_content = f.read()
    assert "ssl_certificate" in config_content
    assert "ssl_certificate_key" in config_content
    assert "#ssl_certificate" not in config_content
    assert "#ssl_certificate_key" not in config_content
