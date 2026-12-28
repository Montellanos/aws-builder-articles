# Changelog

Cambios de la imagen `aspnet-runtime`, con el motivo de cada uno y lo que queda pendiente. Cada sección corresponde a un tag.

## 10.0-alpine3.25 (2026-12-27)

Primera versión, basada en la imagen oficial `alpine:3.25.1`.

### Agregado

- Runtime de ASP.NET Core 10.0.16.
- Puerto `8080` declarado con `EXPOSE`.

### Seguridad

Se fijan versiones con parches de seguridad de OpenSSL, BusyBox y zlib. Trivy no reporta vulnerabilidades en los paquetes del sistema.

### Pendiente

No hay vulnerabilidades conocidas pendientes en esta versión.

### Ten en cuenta

- Se ejecutó una aplicación web mínima compilada con `aspnet-builder`, incluido el formato de culturas como `es-ES`.
- `EXPOSE 8080` solo documenta el puerto. Para que la aplicación escuche en él, define `ASPNETCORE_HTTP_PORTS=8080`, como en la guía de uso.

Los resultados corresponden al análisis con Trivy del 2026-12-27; pueden aparecer vulnerabilidades nuevas después de esa fecha.
