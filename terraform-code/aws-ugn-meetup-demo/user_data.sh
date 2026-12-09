#!/bin/bash
# Runs once, on the instance's first boot: install nginx and add our page.
apt-get update && apt-get install -y nginx

cat > /var/www/html/index.html <<'EOF'
<!DOCTYPE html>
<html>
<head>
<title>Terraform on AWS demo</title>
<style>
html { color-scheme: light dark; }
body { width: 35em; margin: 0 auto; font-family: Tahoma, Verdana, Arial, sans-serif; }
</style>
</head>
<body>
<h1>Welcome to Terraform on AWS demo!</h1>
<p>If you see this page, the demo is working. Everything behind it, from the
VPC to this DNS name, was built with Terraform.</p>
<p>The code is on GitHub at
<a href="https://github.com/tuladhar/aws-ugn-meetup">github.com/tuladhar/aws-ugn-meetup</a>.</p>
<p><em>Thank you for listening to the talk!</em></p>
</body>
</html>
EOF
