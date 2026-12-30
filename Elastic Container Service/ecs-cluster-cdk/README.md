# Clúster ECS Fargate mínimo con AWS CDK (Python)

Demo práctico y minimalista de infraestructura como código (IaC) para desplegar una imagen de **Amazon ECR Public** (`public.ecr.aws/f5n8j7b0/montellanos/nginx:1.30-alpine3.25`) en **Amazon ECS** con **AWS Fargate**.

## Arquitectura

```text
Internet
   │  HTTP :80
   ▼
[ Subred Pública (VPC sin NAT Gateway) ]
   └── ECS Fargate Service        (0.25 vCPU / 512 MiB, IP pública)
          │                        EcsServiceSecurityGroup:
          │                        - Entrada: HTTP :80
          │                        - Salida:  HTTPS :443 (ECR Public y Logs)
          ▼
       [ CloudWatch Logs ]        (/ecs/demo-fargate-nginx, retención 7 días)
```

### Decisiones de diseño

- **Sin NAT Gateway ni ALB:** Se mantiene el stack lo más simple y económico posible (~\$0.012 USD/hora) para demostrar el despliegue de una imagen de ECR en ECS Fargate en ~2 minutos.
- **Security Group con salida restringida (`allow_all_outbound=False`):** Aunque acepta HTTP (`80`) para la prueba, la salida está limitada únicamente a HTTPS (`443`) para descargar la imagen de ECR Public y enviar logs a CloudWatch.
- **Fargate mínimo:** `256` unidades de CPU (`0.25 vCPU`) y `512 MiB` de memoria.
- **Limpieza automática de logs:** El `LogGroup` tiene `RemovalPolicy.DESTROY` para que `cdk destroy` elimine todos los recursos sin dejar residuos.

## Requisitos previos

- Python 3.10+
- Node.js 18+ y AWS CDK CLI (`npm install -g aws-cdk`)
- Credenciales de AWS configuradas (`aws configure` o SSO)
- Cuenta/región inicializada con CDK (`cdk bootstrap`)

## Instalación y despliegue

```bash
cd "Elastic Container Service/ecs-cluster-cdk"

python -m venv .venv
# En Git Bash (Windows):
source .venv/Scripts/activate
# En Linux/macOS:
# source .venv/bin/activate

python -m pip install --upgrade pip
pip install -e .

# Verificar la plantilla CloudFormation generada
cdk synth

# Desplegar el stack
cdk deploy
```

## Cómo probar el contenedor

Como este demo no utiliza Load Balancer, entra en la consola de **Amazon ECS → Clusters → `demo-fargate-cluster` → Tasks**, abre la tarea en ejecución, verifica que su estado sea `HEALTHY` y copia su **Public IP**. Luego abre en tu navegador:

- `http://<IP-PUBLICA>` → Página de bienvenida de Nginx.
- `http://<IP-PUBLICA>/api/health` → Respuesta JSON `{"status": "UP"}`.

## Limpieza

Para evitar cargos continuos por la tarea Fargate activa, destruye el stack al terminar tus pruebas:

```bash
cdk destroy
```
