# Cómo usar la imagen aspnet-runtime

## Descargarla

```bash
docker pull public.ecr.aws/f5n8j7b0/montellanos/aspnet-runtime:10.0-alpine3.25
```

## Usarla en tu aplicación

La primera etapa compila con `aspnet-builder` y la segunda ejecuta el resultado con `aspnet-runtime`. Así, la imagen final no incluye el código fuente ni las herramientas de compilación.

```dockerfile
FROM public.ecr.aws/f5n8j7b0/montellanos/aspnet-builder:10.0-alpine3.25 AS build

WORKDIR /src

COPY . .

RUN dotnet publish -c Release -o /out

FROM public.ecr.aws/f5n8j7b0/montellanos/aspnet-runtime:10.0-alpine3.25

WORKDIR /app

COPY --from=build /out .

ENV ASPNETCORE_HTTP_PORTS=8080

USER nobody

EXPOSE 8080

CMD ["dotnet", "app.dll"]
```

Cambia `app.dll` por el nombre de tu proyecto. `ASPNETCORE_HTTP_PORTS` define el puerto en el que escucha la aplicación.

Agrega un `.dockerignore` para no copiar archivos generados ni privados:

```
bin
obj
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
