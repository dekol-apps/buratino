FROM nginx:1.27-alpine

COPY nginx.conf /etc/nginx/conf.d/default.conf
COPY index.html style.css README.html LICENSE /usr/share/nginx/html/
COPY illustration/ /usr/share/nginx/html/illustration/

EXPOSE 80
