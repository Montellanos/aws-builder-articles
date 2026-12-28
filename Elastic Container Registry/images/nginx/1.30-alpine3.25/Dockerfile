FROM --platform=$BUILDPLATFORM alpine:3.25.1

LABEL maintainer="Jorge Montellanos Díaz"
LABEL description="Imagen base de nginx sobre Alpine Linux, de uso libre y para la comunidad"
LABEL version="1.30-alpine3.25"
LABEL license="MIT"

ENV NGINX_VERSION=1.30.9-r0

RUN apk update && apk add --no-cache \
  nginx=${NGINX_VERSION} \
  nginx-mod-http-headers-more=${NGINX_VERSION} \
  libcrypto3=3.5.10-r0 \
  libssl3=3.5.10-r0 \
  musl=1.2.6-r7 \
  musl-utils=1.2.6-r7 \
  busybox=1.38.0-r13 \
  busybox-extras=1.38.0-r13 \
  zlib=1.4-r0

COPY ./default.conf /etc/nginx/http.d/default.conf
COPY ./html /etc/nginx/html

EXPOSE 80

CMD ["nginx", "-g", "daemon off;"]
