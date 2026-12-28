# Changelog

Cambios de la imagen `python`, con el motivo de cada uno y lo que queda pendiente. Cada sección corresponde a un tag.

## 3.14-alpine3.25 (2026-12-27)

Primera versión, basada en la imagen oficial `alpine:3.25.1`.

### Agregado

- Python 3.14.11 y pip 26.3.1, en un entorno virtual activo en `/opt/venv`.
- `git`, `jq`, `yq` y el comando `openssl`.
- Carga automática de la carpeta `site-packages` del directorio de trabajo, si existe.
- Puerto `8080` declarado con `EXPOSE`.

### Seguridad

**Paquetes de Alpine.** Se fijan versiones con parches de seguridad de OpenSSL, BusyBox y zlib.

**pip.** La versión 26.3.1 lleva dentro una parte de `setuptools` 70.3.0, el módulo `pkg_resources`, que Trivy reporta con CVE-2025-47273 (alta), CVE-2026-59890 (media) y GHSA-xmj3-9gf7-h52w (baja). pip no puede usar ese módulo en Python 3.14, así que se elimina junto con su entrada en el inventario de componentes de pip. No afecta al `setuptools` que instales en tu proyecto.

Trivy no reporta vulnerabilidades en esta versión.

### Pendiente

- **Quitar este ajuste** cuando una versión nueva de pip ya no incluya `pkg_resources`.

### Ten en cuenta

- Se instaló Flask con `pip` y se ejecutó un servidor mínimo.
- Si creas otro entorno virtual o cambias la versión de pip, el pip nuevo volverá a incluir `pkg_resources`.
- Al iniciar, Python agrega a sus rutas la carpeta `site-packages` del directorio de trabajo. Ejecuta Python solo en directorios cuyo contenido controles.
- Las dependencias que no publican paquetes para Alpine (musl) necesitan compilarse, y la imagen no incluye compilador.
- `EXPOSE 8080` solo documenta el puerto; la aplicación debe configurarse para escuchar en él.

Los resultados corresponden al análisis con Trivy del 2026-12-27; pueden aparecer vulnerabilidades nuevas después de esa fecha.
