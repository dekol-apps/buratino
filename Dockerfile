FROM nginx:stable-alpine
RUN apk add --no-cache curl

# Clean up any existing nginx content and cache
RUN rm -rf /usr/share/nginx/html/* && \
    rm -rf /var/cache/nginx/* && \
    rm -rf /tmp/nginx/*

COPY nginx.conf /etc/nginx/conf.d/default.conf
COPY index.html style.css README.html LICENSE /usr/share/nginx/html/

# Force cache busting for illustrations by adding a timestamp argument
ARG BUILD_TIMESTAMP
COPY illustration/ /usr/share/nginx/html/illustration/

# Verify illustration files were copied with timestamps
RUN ls -la /usr/share/nginx/html/illustration/ | head -5 && \
    echo "Build timestamp: ${BUILD_TIMESTAMP}"

EXPOSE 80
