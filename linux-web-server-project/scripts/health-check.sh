#!/bin/bash

echo "=================================="
echo "   LINUX WEB SERVER HEALTH CHECK"
echo "=================================="

# Check Nginx
if systemctl is-active --quiet nginx; then
    echo "[PASS] Nginx is running"
else
    echo "[FAIL] Nginx is not running"
fi

# Check PHP-FPM
if systemctl is-active --quiet php8.5-fpm; then
    echo "[PASS] PHP-FPM is running"
else
    echo "[FAIL] PHP-FPM is not running"
fi

# Check HTTPS website
if curl -fsS https://localhost > /dev/null; then
    echo "[PASS] HTTPS website is accessible"
else
    echo "[FAIL] HTTPS website is not accessible"
fi

# Check HTTP redirection
if curl -s -o /dev/null -w "%{http_code}" http://localhost | grep -q "^301$"; then
    echo "[PASS] HTTP redirects to HTTPS"
else
    echo "[FAIL] HTTP redirection failed"
fi

echo "=================================="
echo "       HEALTH CHECK COMPLETED"
echo "=================================="
