FROM --platform=$BUILDPLATFORM alpine:3.25.1

LABEL maintainer="Jorge Montellanos Díaz"
LABEL description="Imagen para compilar aplicaciones Go sobre Alpine Linux, de uso libre y para la comunidad"
LABEL version="1.27-alpine3.25"
LABEL license="MIT"

RUN apk update && apk add --no-cache \
  libcrypto3=3.5.10-r0 \
  libssl3=3.5.10-r0 \
  busybox=1.38.0-r13 \
  busybox-binsh=1.38.0-r13 \
  ssl_client=1.38.0-r13 \
  zlib=1.4-r0 \
  go=1.27.5-r0

ENV CGO_ENABLED=0 \
    GOTOOLCHAIN=local