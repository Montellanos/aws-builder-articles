# java-builder

Imagen para compilar aplicaciones Java con Maven sobre Alpine Linux, como las de Spring Boot. Está pensada para usarse como primera etapa de un build, junto con `java-runtime`. Es de uso libre y está hecha para la comunidad.

## Qué hace

Toma la imagen oficial de Alpine y le hace tres cambios:

1. **Corrige vulnerabilidades.** Instala versiones con parches de seguridad de los paquetes de Alpine.
2. **Instala OpenJDK 25 y Maven 3.10**, con `JAVA_HOME` ya configurado.
3. **Agrega herramientas de uso común.** Incluye `git`, `curl`, `jq`, para leer y transformar JSON, y `xmlstarlet`, para leer y modificar XML como el `pom.xml`.

## Versiones disponibles

- `25.0-maven3.10-alpine3.25`: OpenJDK 25.0.5.1 y Maven 3.10.1, sobre Alpine 3.25.1, para x86-64.

## Cómo usarla

Consulta la [guía de uso](https://github.com/Montellanos/aws-builder-articles/blob/main/Elastic%20Container%20Registry/images/java/builder/USAGE.md), con el comando de descarga y un Dockerfile de ejemplo.

## Cambios

El [changelog](https://github.com/Montellanos/aws-builder-articles/blob/main/Elastic%20Container%20Registry/images/java/builder/CHANGELOG.md) detalla qué incluye cada versión, por qué y qué queda pendiente.

## Código fuente

El Dockerfile de cada versión está en [GitHub](https://github.com/Montellanos/aws-builder-articles/tree/main/Elastic%20Container%20Registry/images/java/builder).

## Licencia

Puedes usarla, modificarla y redistribuirla, también en proyectos comerciales, según los términos de la [licencia MIT](https://github.com/Montellanos/aws-builder-articles/blob/main/LICENSE). Alpine y los demás componentes incluidos conservan sus propias licencias. Se ofrece tal cual, sin garantías.

Creado y mantenido por Jorge Montellanos Díaz.
