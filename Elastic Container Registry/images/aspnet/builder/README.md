# aspnet-builder

Imagen para compilar aplicaciones ASP.NET Core sobre Alpine Linux. Incluye el SDK de .NET 10 y está pensada para usarse como primera etapa de un build, junto con `aspnet-runtime`. Es de uso libre y está hecha para la comunidad.

## Qué hace

Toma la imagen oficial de Alpine y le hace dos cambios:

1. **Corrige vulnerabilidades.** Instala versiones con parches de seguridad de los paquetes de Alpine.
2. **Instala el SDK de .NET 10**, con el comando `dotnet` para restaurar, compilar y publicar proyectos.

## Versiones disponibles

- `10.0-alpine3.25`: SDK de .NET 10.0.405, sobre Alpine 3.25.1, para x86-64.

## Cómo usarla

Consulta la [guía de uso](https://github.com/Montellanos/aws-builder-articles/blob/main/Elastic%20Container%20Registry/images/aspnet/builder/USAGE.md), con el comando de descarga y un Dockerfile de ejemplo.

## Cambios

El [changelog](https://github.com/Montellanos/aws-builder-articles/blob/main/Elastic%20Container%20Registry/images/aspnet/builder/CHANGELOG.md) detalla qué incluye cada versión, por qué y qué queda pendiente.

## Código fuente

El Dockerfile de cada versión está en [GitHub](https://github.com/Montellanos/aws-builder-articles/tree/main/Elastic%20Container%20Registry/images/aspnet/builder).

## Licencia

Puedes usarla, modificarla y redistribuirla, también en proyectos comerciales, según los términos de la [licencia MIT](https://github.com/Montellanos/aws-builder-articles/blob/main/LICENSE). Alpine y los demás componentes incluidos conservan sus propias licencias. Se ofrece tal cual, sin garantías.

Creado y mantenido por Jorge Montellanos Díaz.
