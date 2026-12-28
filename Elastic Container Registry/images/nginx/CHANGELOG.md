# Changelog

Cambios de la imagen `nginx`, con el motivo de cada uno y lo que queda pendiente. Cada sección corresponde a un tag.

## 1.30-alpine3.25 (2026-12-27)

Primera versión, basada en la imagen oficial `alpine:3.25.1`.

### Agregado

- nginx 1.30.9 y el módulo `headers-more`.
- Configuración por defecto en `/etc/nginx/http.d/default.conf`.
- Ruta `/api/health`, que responde con el estado del servidor.
- Páginas de inicio y de error por defecto.

### Seguridad

Se fijan versiones con parches de seguridad de OpenSSL, BusyBox, musl y zlib. Trivy no reporta vulnerabilidades en los paquetes del sistema.

### Pendiente

No hay vulnerabilidades conocidas pendientes en esta versión.

### Ten en cuenta

- Se validó la configuración con `nginx -t` y se publicó una página estática.
- El proceso principal se ejecuta como `root` para poder usar el puerto 80; los procesos que atienden las peticiones usan el usuario `nginx`.
- La configuración por defecto no incluye HTTPS. Úsala detrás de un balanceador que lo gestione o agrega tu propia configuración.

Los resultados corresponden al análisis con Trivy del 2026-12-27; pueden aparecer vulnerabilidades nuevas después de esa fecha.
