# Changelog

Cambios de la imagen `node`, con el motivo de cada uno y lo que queda pendiente. Cada sección corresponde a un tag.

## 26.15-alpine3.25 (2026-12-27)

Primera versión, basada en la imagen oficial `node:26.15.1-alpine3.25`.

### Agregado

- `git`, para descargar código desde repositorios.
- `jq`, para leer y transformar JSON.
- El comando `openssl`.
- Puerto `3000` declarado con `EXPOSE`.

### Seguridad

**Paquetes de Alpine.** Se fijan versiones con parches de seguridad de OpenSSL, BusyBox, musl y zlib. Trivy no reporta vulnerabilidades en los paquetes del sistema.

**npm.** Pasa de 11.21.3, la versión que trae la imagen oficial, a 12.2.3. Esta versión, la más reciente, todavía incluye dependencias vulnerables, así que se reemplazan dentro de npm:

- `glob` 13.0.6 → 14.0.9: corrige CVE-2026-118773 y CVE-2026-137196 (denegación de servicio).
- `minimatch` 10.2.5 → 11.0.28: corrige CVE-2026-118764 (denegación de servicio) y CVE-2026-140006 (patrones que pueden coincidir con textos no previstos).
- `postcss-selector-parser` 7.1.6 → 7.2.1: corrige CVE-2026-144684 (denegación de servicio).

También se instalan `path-scurry` 3.0.3, `brace-expansion` 5.1.6 y `@isaacs/nonrecursive-glob-match` 1.1.13, que las versiones nuevas de `glob` y `minimatch` necesitan.

### Pendiente

- **`tar` 7.5.22, incluido en npm:** 22 vulnerabilidades altas y 1 media. Casi todas se corrigen en `tar` 8, un cambio de versión mayor que npm todavía no incorpora.
- **`promzard` 4.0.0, incluido en npm:** CVE-2026-127109, alta. No existe una versión corregida. npm lo usa en `npm init`.
- **Quitar los reemplazos de npm** cuando una versión nueva ya incluya las dependencias corregidas.

### Ten en cuenta

- `glob` y `minimatch` suben de versión mayor respecto a la que npm declara. Se probaron los comandos `install`, `ci`, `update`, `init`, `pack`, `query`, `diff`, `audit` y `npx`, pero npm no soporta oficialmente esta combinación.
- npm 12 bloquea por defecto las dependencias que se instalan desde git. Si tu proyecto las usa, agrega `--allow-git=all` a `npm install`.
- `EXPOSE 3000` solo documenta el puerto; la aplicación debe configurarse para escuchar en él.

Los resultados corresponden al análisis con Trivy del 2026-12-27; pueden aparecer vulnerabilidades nuevas después de esa fecha.
