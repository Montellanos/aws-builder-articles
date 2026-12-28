# Changelog

Cambios de la imagen `java-runtime`, con el motivo de cada uno y lo que queda pendiente. Cada sección corresponde a un tag.

## 25.0-alpine3.25 (2026-12-27)

Primera versión, basada en la imagen oficial `alpine:3.25.1`.

### Agregado

- OpenJDK 25.0.5.1 (JRE).
- `JAVA_HOME` configurado.
- Puerto `8080` declarado con `EXPOSE`.

### Seguridad

Se fijan versiones con parches de seguridad de OpenSSL, BusyBox, musl y zlib, además de otras librerías del sistema. Trivy no reporta vulnerabilidades en los paquetes del sistema.

### Pendiente

No hay vulnerabilidades conocidas pendientes en esta versión.

### Ten en cuenta

- Se ejecutó un servidor HTTP mínimo compilado con `java-builder`. No se ha probado con un proyecto de Spring Boot.
- `EXPOSE 8080` solo documenta el puerto; la aplicación debe configurarse para escuchar en él.

Los resultados corresponden al análisis con Trivy del 2026-12-27; pueden aparecer vulnerabilidades nuevas después de esa fecha.
