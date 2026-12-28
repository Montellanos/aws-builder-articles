FROM --platform=$BUILDPLATFORM alpine:3.25.1

LABEL maintainer="Jorge Montellanos Díaz"
LABEL description="Imagen para compilar aplicaciones Java con Maven sobre Alpine Linux, de uso libre y para la comunidad"
LABEL version="25.0-maven3.10-alpine3.25"
LABEL license="MIT"

ENV JAVA_HOME=/usr/lib/jvm/java-25-openjdk
ENV PATH="${JAVA_HOME}/bin:${PATH}"

RUN apk update && apk add --no-cache \
  maven=3.10.1-r0 \
  openjdk25-jdk=25.0.5.1_p2-r1 \
  git=2.56.1-r0 \
  xmlstarlet=1.7.0-r0 \
  libcrypto3=3.5.10-r0 \
  libssl3=3.5.10-r0 \
  curl=8.24.0-r0 \
  libcurl=8.24.0-r0 \
  libexpat=2.11.0-r0 \
  musl=1.2.6-r7 \
  musl-utils=1.2.6-r7 \
  libtasn1=4.21.0-r1 \
  binutils=2.45.1-r1 \
  jq=1.8.2-r0 \
  sqlite-libs=3.54.1-r1 \
  openssl=3.5.10-r0 \
  busybox=1.38.0-r13 \
  busybox-binsh=1.38.0-r13 \
  ssl_client=1.38.0-r13 \
  c-ares=1.34.9-r0 \
  libpng=1.6.59-r0 \
  gnupg=2.5.22-r0 \
  zlib=1.4-r0 \
  nghttp2-libs=1.71.0-r0 \
  p11-kit=0.26.2-r1 \
  p11-kit-trust=0.26.2-r1