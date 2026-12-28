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
    cd /tmp && \
    npm pack postcss-selector-parser@7.2.1 && \
    tar -xzf postcss-selector-parser-7.2.1.tgz && \
    rm -rf /usr/local/lib/node_modules/npm/node_modules/postcss-selector-parser && \
    cp -r package /usr/local/lib/node_modules/npm/node_modules/postcss-selector-parser && \
    rm -rf package && \
    npm pack glob@14.0.9 && \
    tar -xzf glob-14.0.9.tgz && \
    rm -rf /usr/local/lib/node_modules/npm/node_modules/glob && \
    cp -r package /usr/local/lib/node_modules/npm/node_modules/glob && \
    rm -rf package && \
    npm pack path-scurry@3.0.3 && \
    tar -xzf path-scurry-3.0.3.tgz && \
    rm -rf /usr/local/lib/node_modules/npm/node_modules/path-scurry && \
    cp -r package /usr/local/lib/node_modules/npm/node_modules/path-scurry && \
    rm -rf package && \
    npm pack @isaacs/nonrecursive-glob-match@1.1.13 && \
    tar -xzf isaacs-nonrecursive-glob-match-1.1.13.tgz && \
    mkdir -p /usr/local/lib/node_modules/npm/node_modules/@isaacs && \
    rm -rf /usr/local/lib/node_modules/npm/node_modules/@isaacs/nonrecursive-glob-match && \
    cp -r package /usr/local/lib/node_modules/npm/node_modules/@isaacs/nonrecursive-glob-match && \
    rm -rf package && \
    npm pack minimatch@11.0.28 && \
    tar -xzf minimatch-11.0.28.tgz && \
    rm -rf /usr/local/lib/node_modules/npm/node_modules/minimatch && \
    cp -r package /usr/local/lib/node_modules/npm/node_modules/minimatch && \
    rm -rf package && \
    npm pack brace-expansion@5.1.6 && \
    tar -xzf brace-expansion-5.1.6.tgz && \
    rm -rf /usr/local/lib/node_modules/npm/node_modules/brace-expansion && \
    cp -r package /usr/local/lib/node_modules/npm/node_modules/brace-expansion && \
    rm -rf package && \
    rm -rf /tmp/* && \
    npm cache clean --force

EXPOSE 3000
