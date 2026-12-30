# Elastic Container Service

Artículos, demos y recursos prácticos en español para desplegar contenedores en AWS con **Amazon Elastic Container Service (ECS)** y **AWS Fargate**.

## Contenido

| Recurso | Descripción | Enlace |
| --- | --- | --- |
| **ecs-cluster-cdk** | Proyecto AWS CDK (Python) para desplegar un clúster ECS Fargate mínimo con una imagen de ECR Public | [Ver proyecto](ecs-cluster-cdk/README.md) |
| **Artículo 3 (borrador)** | Guía paso a paso lista para publicar en AWS Builder Center | [articulo-ecs-fargate-cdk.md](articulo-ecs-fargate-cdk.md) |

## Arquitectura del demo (`ecs-cluster-cdk`)

```text
Internet
   │  HTTP :80
   ▼
[ Subred Pública (VPC sin NAT Gateway) ]
   └── ECS Fargate Service        (0.25 vCPU / 512 MiB, IP pública)
          │                        EcsServiceSecurityGroup:
          │                        - Entrada: HTTP :80
          │                        - Salida:  HTTPS :443 (ECR Public y Logs)
          │                        - Health check: /api/health
          ▼
       [ CloudWatch Logs ]        (/ecs/demo-fargate-nginx, retención 7 días)
```

- **Imagen utilizada:** `public.ecr.aws/f5n8j7b0/montellanos/nginx:1.30-alpine3.25` (del catálogo en [Elastic Container Registry](../Elastic%20Container%20Registry/images/README.md)).
- **Costo estimado de demo:** ~\$0.012 USD/hora mientras la tarea está activa (sin costos fijos de ALB ni NAT Gateway).

## Requisitos previos

- **Python 3.10+**
- **Node.js 18+** y **AWS CDK CLI** (`npm install -g aws-cdk`)
- **AWS CLI** configurado con una cuenta activa (`aws sts get-caller-identity`)
- Cuenta/región inicializada con CDK (`cdk bootstrap`)

## Inicio rápido

```bash
cd "Elastic Container Service/ecs-cluster-cdk"

# 1. Crear y activar entorno virtual
python -m venv .venv
source .venv/Scripts/activate   # En Linux/macOS: source .venv/bin/activate

# 2. Instalar dependencias desde pyproject.toml
python -m pip install --upgrade pip
pip install -e .

# 3. Validar y desplegar
cdk synth
cdk deploy
```

> Si tu cuenta tiene restringida la región por defecto (por ejemplo `us-east-1`), especifica la región permitida en el comando: `AWS_REGION=us-east-2 cdk deploy`.

## Verificación y limpieza

1. En la consola de AWS, ve a **Amazon ECS → Clusters → `demo-fargate-cluster` → Tasks**.
2. Verifica que la tarea esté en estado `RUNNING` y el contenedor en `HEALTHY` (usa el endpoint `/api/health`).
3. Copia la **Public IP** de la tarea y abre en tu navegador:
   - `http://<IP-PUBLICA>`
   - `http://<IP-PUBLICA>/api/health` → `{"status": "UP"}`
4. Al terminar tus pruebas, elimina todos los recursos para evitar cargos:

```bash
cdk destroy
```

## Licencia

El contenido de esta carpeta se distribuye bajo la [licencia MIT](../LICENSE).
