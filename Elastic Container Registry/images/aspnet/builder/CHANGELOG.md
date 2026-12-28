# Changelog

Cambios de la imagen `aspnet-builder`, con el motivo de cada uno y lo que queda pendiente. Cada sección corresponde a un tag.

## 10.0-alpine3.25 (2026-12-27)

Primera versión, basada en la imagen oficial `alpine:3.25.1`.

### Agregado

- SDK de .NET 10.0.405, para compilar y publicar aplicaciones.

### Seguridad

Se fijan versiones con parches de seguridad de OpenSSL, BusyBox y zlib. Trivy no reporta vulnerabilidades en los paquetes del sistema.

### Pendiente

No hay vulnerabilidades conocidas pendientes en esta versión.

### Ten en cuenta

- Se compiló una aplicación web mínima con esta imagen y se ejecutó con `aspnet-runtime`.

Los resultados corresponden al análisis con Trivy del 2026-12-27; pueden aparecer vulnerabilidades nuevas después de esa fecha.
