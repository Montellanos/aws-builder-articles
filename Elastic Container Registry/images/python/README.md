# python

Imagen base de Python sobre Alpine Linux, pensada como punto de partida para construir y ejecutar aplicaciones Python en contenedores. Es de uso libre y está hecha para la comunidad.

## Qué hace

Toma la imagen oficial de Alpine y le hace tres cambios:

1. **Corrige vulnerabilidades.** Instala versiones con parches de seguridad de los paquetes de Alpine.
2. **Instala Python 3.14** con un entorno virtual ya activo en `/opt/venv`, así que `pip install` funciona sin pasos adicionales.
3. **Agrega herramientas de uso común.** Incluye `git`, para descargar código o dependencias desde repositorios, `jq`, para leer y transformar JSON, y `yq`, para hacer lo mismo con YAML.

## Versiones disponibles

- `3.14-alpine3.25`: Python 3.14.11, sobre Alpine 3.25.1, para x86-64.

## Cómo usarla

Consulta la [guía de uso](https://github.com/Montellanos/aws-builder-articles/blob/main/Elastic%20Container%20Registry/images/python/USAGE.md), con el comando de descarga y un Dockerfile de ejemplo.

## Cambios

El [changelog](https://github.com/Montellanos/aws-builder-articles/blob/main/Elastic%20Container%20Registry/images/python/CHANGELOG.md) detalla qué incluye cada versión, por qué y qué queda pendiente.

## Código fuente

El Dockerfile de cada versión está en [GitHub](https://github.com/Montellanos/aws-builder-articles/tree/main/Elastic%20Container%20Registry/images/python).

## Licencia

Puedes usarla, modificarla y redistribuirla, también en proyectos comerciales, según los términos de la [licencia MIT](https://github.com/Montellanos/aws-builder-articles/blob/main/LICENSE). Alpine y los demás componentes incluidos conservan sus propias licencias. Se ofrece tal cual, sin garantías.

Creado y mantenido por Jorge Montellanos Díaz.
