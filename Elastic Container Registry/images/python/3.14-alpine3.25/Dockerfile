FROM --platform=$BUILDPLATFORM alpine:3.25.1

LABEL maintainer="Jorge Montellanos Díaz"
LABEL description="Imagen base de Python sobre Alpine Linux, de uso libre y para la comunidad"
LABEL version="3.14-alpine3.25"
LABEL license="MIT"

ENV PIP_BREAK_SYSTEM_PACKAGES=1

RUN apk update && apk add --no-cache \
  python3=3.14.11-r0 \
  yq-go=4.54.1-r1 \
  jq=1.8.2-r0 \
  git=2.56.1-r0 \
  libcrypto3=3.5.10-r0 \
  libssl3=3.5.10-r0 \
  openssl=3.5.10-r0 \
  busybox=1.38.0-r13 \
  busybox-binsh=1.38.0-r13 \
  ssl_client=1.38.0-r13 \
  zlib=1.4-r0

ENV VIRTUAL_ENV=/opt/venv
RUN python3 -m venv "$VIRTUAL_ENV" \
    && "$VIRTUAL_ENV/bin/pip" install --no-cache-dir pip==26.3.1 \
    && cd "$VIRTUAL_ENV/lib/python3.14/site-packages/pip" \
    && rm -rf _vendor/pkg_resources _internal/metadata/pkg_resources.py \
    && sed -i '/^setuptools==/d' _vendor/vendor.txt \
    && jq 'del(.components[] | select(.name == "setuptools")) | del(.dependencies[] | select(.ref | test("/setuptools@"))) | (.dependencies[] | select(.dependsOn) | .dependsOn) |= map(select(test("/setuptools@") | not))' _vendor/bom.cdx.json > /tmp/bom.json \
    && cat /tmp/bom.json > _vendor/bom.cdx.json \
    && rm /tmp/bom.json
ENV PATH="$VIRTUAL_ENV/bin:$PATH"

RUN echo "import os, site; site.addsitedir(os.path.join(os.getcwd(), 'site-packages'))" \
    > "$(python -c 'import sysconfig; print(sysconfig.get_path("purelib"))')/local-site-packages.pth"

EXPOSE 8080
