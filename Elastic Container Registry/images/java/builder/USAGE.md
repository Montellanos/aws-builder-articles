# Cómo usar la imagen java-builder

## Descargarla

```bash
docker pull public.ecr.aws/f5n8j7b0/montellanos/java-builder:25.0-maven3.10-alpine3.25
```

## Usarla en tu aplicación

La primera etapa compila con `java-builder` y la segunda ejecuta el resultado con `java-runtime`. Así, la imagen final no incluye el código fuente ni las herramientas de compilación.

```dockerfile
FROM public.ecr.aws/f5n8j7b0/montellanos/java-builder:25.0-maven3.10-alpine3.25 AS build

WORKDIR /src

COPY . .

RUN mvn -B package

FROM public.ecr.aws/f5n8j7b0/montellanos/java-runtime:25.0-alpine3.25

WORKDIR /app

COPY --from=build /src/target/*.jar app.jar

USER nobody

EXPOSE 8080

CMD ["java", "-jar", "app.jar"]
```

Funciona con proyectos Maven que generan un solo `.jar` ejecutable, como los de Spring Boot.

Agrega un `.dockerignore` para no copiar archivos generados ni privados:

```
target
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
