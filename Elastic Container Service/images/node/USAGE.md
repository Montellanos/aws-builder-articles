# Cómo usar la imagen node

## Descargarla

```bash
docker pull public.ecr.aws/f5n8j7b0/montellanos/node:26.15-alpine3.25
```

## Usarla como base de tu aplicación

Sirve para cualquier servidor JavaScript. La única regla es que arranque con `npm run start`.

```dockerfile
FROM public.ecr.aws/f5n8j7b0/montellanos/node:26.15-alpine3.25

WORKDIR /app

COPY . .

RUN npm install

USER node

EXPOSE 3000

CMD ["npm", "run", "start"]
```

Agrega un `.dockerignore` para no copiar dependencias locales ni archivos privados:

```
node_modules
dist
.git
.env*
```

## Construirla y ejecutarla

```bash
docker build . -t my-application --no-cache --progress=plain
docker run -d -p 3000:3000 my-application
```

- `--no-cache`: reinstala tus dependencias en cada build, según tu `package-lock.json`.
- `--progress=plain`: muestra la salida completa de cada paso, útil para encontrar errores.
- `-p 3000:3000`: publica el puerto de tu servidor; cambia `3000` si usa otro.
