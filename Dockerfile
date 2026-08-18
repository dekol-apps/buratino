FROM nginx:stable-alpine
RUN apk add --no-cache curl

COPY nginx.conf /etc/nginx/conf.d/default.conf
COPY index.html style.css README.html LICENSE /usr/share/nginx/html/
COPY illustration/ /usr/share/nginx/html/illustration/

EXPOSE 80
