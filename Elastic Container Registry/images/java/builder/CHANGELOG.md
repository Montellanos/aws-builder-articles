# Changelog

Cambios de la imagen `java-builder`, con el motivo de cada uno y lo que queda pendiente. Cada sección corresponde a un tag.

## 25.0-maven3.10-alpine3.25 (2026-12-27)

Primera versión, basada en la imagen oficial `alpine:3.25.1`.

### Agregado

- OpenJDK 25.0.5.1 (JDK) y Maven 3.10.1.
- `git`, `curl`, `jq` y `xmlstarlet`.
- `JAVA_HOME` configurado.

### Seguridad

Se fijan versiones con parches de seguridad de OpenSSL, BusyBox, musl y zlib, además de otras librerías del sistema. Trivy no reporta vulnerabilidades en los paquetes del sistema.

### Pendiente

No hay vulnerabilidades conocidas pendientes en esta versión.

### Ten en cuenta

- Se compiló un servidor HTTP mínimo con Maven y se ejecutó con `java-runtime`. No se ha probado con un proyecto de Spring Boot.

Los resultados corresponden al análisis con Trivy del 2026-12-27; pueden aparecer vulnerabilidades nuevas después de esa fecha.
