# go-runtime

Imagen mínima para ejecutar aplicaciones Go ya compiladas sobre Alpine Linux. No incluye Go; para compilar está `go-builder`. Es de uso libre y está hecha para la comunidad.

## Qué hace

Toma la imagen oficial de Alpine y le hace dos cambios:

1. **Corrige vulnerabilidades.** Instala versiones con parches de seguridad de los paquetes de Alpine.
2. **Mantiene la imagen al mínimo.** Un binario estático de Go no necesita nada más para ejecutarse.

## Versiones disponibles

- `1.27-alpine3.25`: para binarios compilados con Go 1.27, sobre Alpine 3.25.1, para x86-64.

## Cómo usarla

Consulta la [guía de uso](https://github.com/Montellanos/aws-builder-articles/blob/main/Elastic%20Container%20Registry/images/go/runtime/USAGE.md), con el comando de descarga y un Dockerfile de ejemplo.

## Cambios

El [changelog](https://github.com/Montellanos/aws-builder-articles/blob/main/Elastic%20Container%20Registry/images/go/runtime/CHANGELOG.md) detalla qué incluye cada versión, por qué y qué queda pendiente.

## Código fuente

El Dockerfile de cada versión está en [GitHub](https://github.com/Montellanos/aws-builder-articles/tree/main/Elastic%20Container%20Registry/images/go/runtime).

## Licencia

Puedes usarla, modificarla y redistribuirla, también en proyectos comerciales, según los términos de la [licencia MIT](https://github.com/Montellanos/aws-builder-articles/blob/main/LICENSE). Alpine y los demás componentes incluidos conservan sus propias licencias. Se ofrece tal cual, sin garantías.

Creado y mantenido por Jorge Montellanos Díaz.
