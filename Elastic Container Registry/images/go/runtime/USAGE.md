# Cómo usar la imagen go-runtime

## Descargarla

```bash
docker pull public.ecr.aws/f5n8j7b0/montellanos/go-runtime:1.27-alpine3.25
```

## Usarla en tu aplicación

La primera etapa compila con `go-builder` y la segunda ejecuta el resultado con `go-runtime`. Así, la imagen final no incluye el código fuente ni las herramientas de compilación.

```dockerfile
FROM public.ecr.aws/f5n8j7b0/montellanos/go-builder:1.27-alpine3.25 AS build

WORKDIR /src

COPY . .

RUN go build -o /out/app .

FROM public.ecr.aws/f5n8j7b0/montellanos/go-runtime:1.27-alpine3.25

WORKDIR /app

COPY --from=build /out/app .

USER nobody

EXPOSE 8080

CMD ["./app"]
```

Si tu paquete `main` está en otra carpeta, cambia el punto final de `go build` por su ruta, por ejemplo `./cmd/server`.

Agrega un `.dockerignore` para no copiar archivos generados ni privados:

```
.git
.env*
```

## Construirla y ejecutarla

```bash
docker build . -t my-application --no-cache --progress=plain
docker run -d -p 8080:8080 my-application
```

- `--no-cache`: ejecuta todos los pasos de nuevo, sin reutilizar resultados anteriores.
- `--progress=plain`: muestra la salida completa de cada paso, útil para encontrar errores.
- `-p 8080:8080`: publica el puerto de tu servidor en el `8080` de tu equipo.
