# Imágenes de contenedor

Imágenes base de uso libre para la comunidad, publicadas en Amazon ECR Public. Cada una parte de una imagen oficial, corrige vulnerabilidades y agrega herramientas de uso común.

## Imágenes disponibles

| Imagen | Descripción | Repositorio | Documentación |
| --- | --- | --- | --- |
| aspnet-builder | Compilar ASP.NET Core 10 | `public.ecr.aws/f5n8j7b0/montellanos/aspnet-builder` | [Acerca de](aspnet/builder/README.md) · [Uso](aspnet/builder/USAGE.md) |
| aspnet-runtime | Ejecutar ASP.NET Core 10 | `public.ecr.aws/f5n8j7b0/montellanos/aspnet-runtime` | [Acerca de](aspnet/runtime/README.md) · [Uso](aspnet/runtime/USAGE.md) |
| go-builder | Compilar Go 1.27 | `public.ecr.aws/f5n8j7b0/montellanos/go-builder` | [Acerca de](go/builder/README.md) · [Uso](go/builder/USAGE.md) |
| go-runtime | Ejecutar binarios de Go | `public.ecr.aws/f5n8j7b0/montellanos/go-runtime` | [Acerca de](go/runtime/README.md) · [Uso](go/runtime/USAGE.md) |
| java-builder | Compilar Java 25 con Maven | `public.ecr.aws/f5n8j7b0/montellanos/java-builder` | [Acerca de](java/builder/README.md) · [Uso](java/builder/USAGE.md) |
| java-runtime | Ejecutar Java 25 | `public.ecr.aws/f5n8j7b0/montellanos/java-runtime` | [Acerca de](java/runtime/README.md) · [Uso](java/runtime/USAGE.md) |
| nginx | nginx sobre Alpine Linux | `public.ecr.aws/f5n8j7b0/montellanos/nginx` | [Acerca de](nginx/README.md) · [Uso](nginx/USAGE.md) |
| node | Node.js sobre Alpine Linux | `public.ecr.aws/f5n8j7b0/montellanos/node` | [Acerca de](node/README.md) · [Uso](node/USAGE.md) |
| python | Python sobre Alpine Linux | `public.ecr.aws/f5n8j7b0/montellanos/python` | [Acerca de](python/README.md) · [Uso](python/USAGE.md) |

## Estructura

Cada imagen tiene su propia carpeta, con una subcarpeta por versión. `aspnet`, `go` y `java` se dividen en `builder`, para compilar, y `runtime`, para ejecutar:

```
images/
├── aspnet/
│   ├── builder/
│   └── runtime/
├── go/
│   ├── builder/
│   └── runtime/
├── java/
│   ├── builder/
│   └── runtime/
├── nginx/
├── node/
│   ├── README.md            Qué hace la imagen y sus versiones
│   ├── USAGE.md             Cómo usarla
│   ├── CHANGELOG.md         Qué cambió, por qué y qué queda pendiente
│   ├── logo.png
│   └── 26.15-alpine3.25/    Una carpeta por versión, con el nombre del tag
│       ├── Dockerfile
│       └── LICENSE
└── python/
```

Todas las imágenes tienen los mismos archivos que `node`.

## Licencia

El código de esta carpeta se distribuye bajo la [licencia MIT](../../LICENSE). El software incluido en cada imagen conserva su propia licencia.
