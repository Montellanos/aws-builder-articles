# Cómo usar la imagen nginx

## Descargarla

```bash
docker pull public.ecr.aws/f5n8j7b0/montellanos/nginx:1.30-alpine3.25
```

## Usarla para publicar un sitio estático

Copia tus archivos en `/etc/nginx/html`. La única regla es que haya un `index.html`.

```dockerfile
FROM public.ecr.aws/f5n8j7b0/montellanos/nginx:1.30-alpine3.25

COPY . /etc/nginx/html
```

Agrega un `.dockerignore` para no copiar archivos generados ni privados:

```
Dockerfile
.dockerignore
.git
.env*
```

## Usar tu propia configuración

Guarda tus páginas en una carpeta, por ejemplo `site`, y copia aparte tu archivo de configuración:

```dockerfile
FROM public.ecr.aws/f5n8j7b0/montellanos/nginx:1.30-alpine3.25

COPY default.conf /etc/nginx/http.d/default.conf
COPY site /etc/nginx/html
```

## Construirla y ejecutarla

```bash
docker build . -t my-application --no-cache --progress=plain
docker run -d -p 8080:80 my-application
```

- `--no-cache`: ejecuta todos los pasos de nuevo, sin reutilizar resultados anteriores.
- `--progress=plain`: muestra la salida completa de cada paso, útil para encontrar errores.
- `-p 8080:80`: publica el puerto de tu servidor en el `8080` de tu equipo.

## Comprobar el estado

Con el contenedor en ejecución y la configuración por defecto:

```bash
curl http://localhost:8080/api/health
```
