
# Linux Web Server Project

## Project Overview

This project demonstrates how to configure, deploy, secure, and monitor a Linux-based web server using Ubuntu, Nginx, and PHP-FPM.

A dynamic website is hosted locally on an Ubuntu VirtualBox machine. HTTPS encryption, firewall rules, security headers, Linux permissions, and Bash health-check automation are configured to improve server security and reliability.

## Technologies Used

- Ubuntu Linux
- Nginx Web Server
- PHP 8.5
- PHP-FPM
- HTML and CSS
- OpenSSL (SSL/TLS)
- UFW Firewall
- Bash Scripting
- Git and GitHub

## Project Architecture

The project uses Nginx as the web server and PHP-FPM to process dynamic PHP requests.

### Workflow Diagram

```text
             ┌─────────────────────────┐
             │      USER / BROWSER     │
             └────────────┬────────────┘
                          │
                          ▼
             ┌─────────────────────────┐
             │     HTTP REQUEST        │
             │       PORT 80           │
             └────────────┬────────────┘
                          │
                          ▼
             ┌─────────────────────────┐
             │      UFW FIREWALL       │
             │   ALLOW PORTS 80, 443   │
             └────────────┬────────────┘
                          │
                          ▼
             ┌─────────────────────────┐
             │     NGINX SERVER        │
             └────────────┬────────────┘
                          │
                          ▼
             ┌─────────────────────────┐
             │    HTTP TO HTTPS        │
             │    301 REDIRECTION      │
             └────────────┬────────────┘
                          │
                          ▼
             ┌─────────────────────────┐
             │     HTTPS PORT 443      │
             │     SSL/TLS             │
             └────────────┬────────────┘
                          │
                          ▼
             ┌─────────────────────────┐
             │   NGINX SERVER BLOCK    │
             └────────────┬────────────┘
                          │
                          ▼
             ┌─────────────────────────┐
             │      WEBSITE ROOT       │
             │ /var/www/linux-web-server│
             └────────────┬────────────┘
                          │
                          ▼
                  ┌───────────────┐
                  │ REQUEST TYPE? │
                  └───────┬───────┘
                          │
              ┌───────────┴───────────┐
              │                       │
              ▼                       ▼
     ┌──────────────────┐    ┌──────────────────┐
     │    PHP FILE      │    │   STATIC FILE    │
     │    index.php     │    │   style.css      │
     └────────┬─────────┘    └────────┬─────────┘
              │                       │
              ▼                       │
     ┌──────────────────┐              │
     │     PHP-FPM      │              │
     │   Execute PHP    │              │
     └────────┬─────────┘              │
              │                       │
              ▼                       │
     ┌──────────────────┐              │
     │  HTML RESPONSE   │              │
     └────────┬─────────┘              │
              │                       │
              └───────────┬───────────┘
                          │
                          ▼
             ┌─────────────────────────┐
             │   BROWSER DISPLAYS      │
             │       WEBSITE           │
             └─────────────────────────┘
```

## Project Features

- Installed and configured Nginx on Ubuntu.
- Hosted a dynamic PHP website.
- Configured PHP-FPM integration with Nginx.
- Created a custom website using HTML, CSS, and PHP.
- Configured HTTPS using an SSL/TLS certificate.
- Redirected HTTP traffic to HTTPS.
- Added HTTP security headers.
- Disabled Nginx server version exposure.
- Configured UFW firewall rules.
- Applied secure Linux file ownership and permissions.
- Created a Bash health-check script.
- Inspected Nginx and PHP-FPM logs.

## SSL/TLS Configuration

A self-signed SSL certificate was generated using OpenSSL.

Certificate location:

`/etc/ssl/certs/linux-web-server.crt`

Private key location:

`/etc/ssl/private/linux-web-server.key`

Enabled protocols:

- TLS 1.2
- TLS 1.3

**Note:** This is a self-signed certificate intended for local testing. It is not a publicly trusted production certificate.

## Firewall Configuration

UFW was configured with the following rules:

| Port | Protocol | Purpose |
|------|----------|---------|
| 80 | TCP | HTTP |
| 443 | TCP | HTTPS |

Default firewall policies:

- Incoming traffic: Deny
- Outgoing traffic: Allow

## Linux File Permissions

Website files are stored in:

`/var/www/linux-web-server`

Ownership:

- Owner: root
- Group: www-data

Permissions:

- Directories: 755
- Files: 644

This allows the web server to read website files without giving it permission to modify them.

## Health Check Automation

A Bash script was created to verify the web server's basic health.

Script location:

`scripts/health-check.sh`

The script checks:

- Nginx service status.
- PHP-FPM service status.
- HTTPS website availability.
- HTTP-to-HTTPS redirection.

Run the script:

```bash
./scripts/health-check.sh
```

## Logs and Troubleshooting

Important log locations:

| Log | Location |
|-----|----------|
| Nginx access log | `/var/log/nginx/linux-web-server.access.log` |
| Nginx error log | `/var/log/nginx/linux-web-server.error.log` |
| PHP-FPM service log | `journalctl -u php8.5-fpm` |
| Nginx service log | `journalctl -u nginx` |

Useful troubleshooting commands:

```bash
sudo nginx -t
sudo systemctl status nginx
sudo systemctl status php8.5-fpm
sudo tail -f /var/log/nginx/linux-web-server.error.log
sudo ufw status verbose
```

## Project Directory Structure

```text
linux-web-server-project/
│
├── website/
│   ├── index.php
│   ├── about.php
│   └── style.css
│
├── nginx/
│
├── scripts/
│   └── health-check.sh
│
├── docs/
│
├── screenshots/
│
└── README.md
```

## Verification

The following checks were performed:

- Nginx service running successfully.
- PHP-FPM service running successfully.
- Website accessible through HTTPS.
- HTTP requests redirected to HTTPS.
- SSL/TLS certificate configured and locally trusted.
- Security headers verified.
- UFW firewall enabled.
- Website permissions configured.
- Bash health-check script executed.

## Key Learnings

Through this project, I gained practical experience in:

- Linux server administration.
- Nginx installation and configuration.
- Web hosting and server blocks.
- PHP-FPM integration.
- SSL/TLS certificate generation.
- HTTP-to-HTTPS redirection.
- Linux ownership and permissions.
- Firewall configuration using UFW.
- Server logs and troubleshooting.
- Bash scripting and automation.

## Future Improvements

- Configure a domain name and trusted Let's Encrypt certificate.
- Configure SSH access with key-based authentication.
- Implement automated backups.
- Add centralized server monitoring.
- Integrate CI/CD deployment using Jenkins.

---
```

Save with `Ctrl + O`, press `Enter`, then `Ctrl + X`.

**Next step:** Run this command to verify the README:

```bash
cat README.md
```

The diagram will appear as connected boxes and arrows in a monospaced text block on GitHub.
