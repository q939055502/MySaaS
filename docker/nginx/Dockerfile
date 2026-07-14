FROM nginx:1.30-alpine

LABEL maintainer="948080782@qq.com"

# 设置时区
ENV TZ=Asia/Shanghai

# 如果没有正式 SSL 证书，生成自签名证书（仅开发/测试用，生产环境请替换为正式证书）
RUN mkdir -p /etc/nginx/ssl && \
    if [ ! -f /etc/nginx/ssl/server.pem ] || [ ! -f /etc/nginx/ssl/server.key ]; then \
        apk add --no-cache openssl && \
        openssl req -x509 -nodes -days 3650 -newkey rsa:2048 \
            -keyout /etc/nginx/ssl/server.key \
            -out /etc/nginx/ssl/server.pem \
            -subj "/CN=localhost" && \
        chmod 644 /etc/nginx/ssl/server.pem && \
        chmod 600 /etc/nginx/ssl/server.key && \
        echo "⚠️ 已生成自签名证书，生产环境请替换为正式 SSL 证书"; \
    fi
