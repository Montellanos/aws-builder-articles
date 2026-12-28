# Imágenes de contenedor

Imágenes base de uso libre para la comunidad, publicadas en Amazon ECR Public. Cada una parte de una imagen oficial, corrige vulnerabilidades y agrega herramientas de uso común.

## Imágenes disponibles

| Imagen | Descripción | Repositorio | Documentación |
| --- | --- | --- | --- |
| node | Node.js sobre Alpine Linux | `public.ecr.aws/f5n8j7b0/montellanos/node` | [Acerca de](node/README.md) · [Uso](node/USAGE.md) |

## Estructura

Cada imagen tiene su propia carpeta, con una subcarpeta por versión:

```
images/
└── node/
    ├── README.md            Qué hace la imagen y sus versiones
    ├── USAGE.md             Cómo usarla
    ├── logo.png
    └── 26.15-alpine3.25/    Una carpeta por versión, con el nombre del tag
        ├── Dockerfile
        └── LICENSE
```

## Licencia

El código de esta carpeta se distribuye bajo la [licencia MIT](../../LICENSE). El software incluido en cada imagen conserva su propia licencia.
