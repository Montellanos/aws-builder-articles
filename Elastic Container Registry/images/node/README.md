# node

Imagen base de Node.js sobre Alpine Linux, pensada como punto de partida para construir y ejecutar aplicaciones Node.js en contenedores. Es de uso libre y está hecha para la comunidad.

## Qué hace

Toma la imagen oficial de Node.js sobre Alpine y le hace dos cambios:

1. **Corrige vulnerabilidades.** Actualiza npm e instala versiones con parches de seguridad de los paquetes de Alpine.
2. **Agrega herramientas de uso común.** Incluye `git`, para descargar código o dependencias desde repositorios, y `jq`, para leer y transformar JSON.

Node.js no se modifica: es el mismo de la imagen oficial.

## Versiones disponibles

- `26.15-alpine3.25`: Node.js 26.15.1 sobre Alpine 3.25, para x86-64.

## Cómo usarla

Consulta la [guía de uso](https://github.com/Montellanos/aws-builder-articles/blob/main/Elastic%20Container%20Registry/images/node/USAGE.md), con el comando de descarga y un Dockerfile de ejemplo.

## Cambios

El [changelog](https://github.com/Montellanos/aws-builder-articles/blob/main/Elastic%20Container%20Registry/images/node/CHANGELOG.md) detalla qué incluye cada versión, por qué y qué queda pendiente.

## Código fuente

El Dockerfile de cada versión está en [GitHub](https://github.com/Montellanos/aws-builder-articles/tree/main/Elastic%20Container%20Registry/images/node).

## Licencia

Puedes usarla, modificarla y redistribuirla, también en proyectos comerciales, según los términos de la [licencia MIT](https://github.com/Montellanos/aws-builder-articles/blob/main/LICENSE). Node.js, Alpine y los demás componentes incluidos conservan sus propias licencias. Se ofrece tal cual, sin garantías.

Creado y mantenido por Jorge Montellanos Díaz.
