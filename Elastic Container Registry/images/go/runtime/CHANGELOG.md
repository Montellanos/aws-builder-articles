# Changelog

Cambios de la imagen `go-runtime`, con el motivo de cada uno y lo que queda pendiente. Cada sección corresponde a un tag.

## 1.27-alpine3.25 (2026-12-27)

Primera versión, basada en la imagen oficial `alpine:3.25.1`.

### Agregado

- Imagen mínima para ejecutar binarios estáticos de Go.
- Puerto `8080` declarado con `EXPOSE`.

### Seguridad

Se fijan versiones con parches de seguridad de OpenSSL, BusyBox y zlib. Trivy no reporta vulnerabilidades en los paquetes del sistema.

### Pendiente

No hay vulnerabilidades conocidas pendientes en esta versión.

### Ten en cuenta

- Se ejecutó un servidor HTTP mínimo compilado con `go-builder`.
- `EXPOSE 8080` solo documenta el puerto; la aplicación debe configurarse para escuchar en él.

Los resultados corresponden al análisis con Trivy del 2026-12-27; pueden aparecer vulnerabilidades nuevas después de esa fecha.
