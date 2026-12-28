FROM --platform=$BUILDPLATFORM node:26.15.1-alpine3.25

LABEL maintainer="Jorge Montellanos Díaz"
LABEL description="Imagen base de Node.js sobre Alpine Linux, de uso libre y para la comunidad"
LABEL version="26.15-alpine3.25"
LABEL license="MIT"

RUN apk update && apk add --no-cache \
  jq=1.8.2-r0 \
  git=2.56.1-r0 \
  libcrypto3=3.5.10-r0 \
  libssl3=3.5.10-r0 \
  openssl=3.5.10-r0 \
  busybox=1.38.0-r13 \
  busybox-binsh=1.38.0-r13 \
  ssl_client=1.38.0-r13 \
  musl=1.2.6-r7 \
  musl-utils=1.2.6-r7 \
  zlib=1.4-r0

RUN npm install -g npm@12.2.3 && \
    npm cache clean --force