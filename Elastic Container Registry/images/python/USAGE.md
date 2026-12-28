# Cómo usar la imagen python

## Descargarla

```bash
docker pull public.ecr.aws/f5n8j7b0/montellanos/python:3.14-alpine3.25
```

## Usarla como base de tu aplicación

Sirve para cualquier aplicación Python. Este ejemplo espera un `requirements.txt` y un archivo de entrada `app.py`.

```dockerfile
FROM public.ecr.aws/f5n8j7b0/montellanos/python:3.14-alpine3.25

WORKDIR /app

COPY . .

RUN pip install --no-cache-dir -r requirements.txt

USER nobody

EXPOSE 8080

CMD ["python", "app.py"]
```

Cambia `app.py` y `8080` por el archivo y el puerto de tu aplicación. El servidor debe escuchar en `0.0.0.0`, no en `127.0.0.1`, para recibir conexiones desde fuera del contenedor.

Agrega un `.dockerignore` para no copiar archivos generados ni privados:

```
__pycache__
.venv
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
