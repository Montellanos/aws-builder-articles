# nginx

Imagen base de nginx sobre Alpine Linux, pensada como punto de partida para publicar sitios estáticos o como proxy inverso. Es de uso libre y está hecha para la comunidad.

## Qué hace

Toma la imagen oficial de Alpine y le hace tres cambios:

1. **Corrige vulnerabilidades.** Instala versiones con parches de seguridad de los paquetes de Alpine.
2. **Instala nginx 1.30** con el módulo `headers-more`, que permite agregar, cambiar o quitar cabeceras HTTP.
3. **Incluye una configuración lista para usar.** Publica el contenido de `/etc/nginx/html` en el puerto 80 y responde en `/api/health` para comprobar el estado del contenedor.

## Versiones disponibles

- `1.30-alpine3.25`: nginx 1.30.9, sobre Alpine 3.25.1, para x86-64.

## Cómo usarla

Consulta la [guía de uso](https://github.com/Montellanos/aws-builder-articles/blob/main/Elastic%20Container%20Registry/images/nginx/USAGE.md), con el comando de descarga y un Dockerfile de ejemplo.

## Cambios

El [changelog](https://github.com/Montellanos/aws-builder-articles/blob/main/Elastic%20Container%20Registry/images/nginx/CHANGELOG.md) detalla qué incluye cada versión, por qué y qué queda pendiente.

## Código fuente

El Dockerfile de cada versión está en [GitHub](https://github.com/Montellanos/aws-builder-articles/tree/main/Elastic%20Container%20Registry/images/nginx).

## Licencia

Puedes usarla, modificarla y redistribuirla, también en proyectos comerciales, según los términos de la [licencia MIT](https://github.com/Montellanos/aws-builder-articles/blob/main/LICENSE). Alpine y los demás componentes incluidos conservan sus propias licencias. Se ofrece tal cual, sin garantías.

Creado y mantenido por Jorge Montellanos Díaz.
