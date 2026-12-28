# Changelog

Cambios de la imagen `go-builder`, con el motivo de cada uno y lo que queda pendiente. Cada sección corresponde a un tag.

## 1.27-alpine3.25 (2026-12-27)

Primera versión, basada en la imagen oficial `alpine:3.25.1`.

### Agregado

- Go 1.27.5.
- `CGO_ENABLED=0`, para generar binarios estáticos.
- `GOTOOLCHAIN=local`, para usar siempre la versión de Go incluida.

### Seguridad

Se fijan versiones con parches de seguridad de OpenSSL, BusyBox y zlib. Trivy no reporta vulnerabilidades en los paquetes del sistema.

### Pendiente

No hay vulnerabilidades conocidas pendientes en esta versión.

### Ten en cuenta

- Se compiló un servidor HTTP mínimo con esta imagen y se ejecutó con `go-runtime`.
- No incluye `git`. Si tu proyecto descarga módulos directamente desde repositorios, instálalo con `apk add --no-cache git`.
- Si tu `go.mod` pide una versión de Go posterior a la 1.27.5, la compilación falla en lugar de descargarla.
- Los proyectos que dependen de cgo no compilan con la configuración por defecto.

Los resultados corresponden al análisis con Trivy del 2026-12-27; pueden aparecer vulnerabilidades nuevas después de esa fecha.
