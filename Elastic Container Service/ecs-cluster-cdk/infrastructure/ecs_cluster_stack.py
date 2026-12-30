"""Stack CDK minimalista: VPC pública sin NAT, clúster ECS Fargate y contenedor Nginx."""

from aws_cdk import (
    CfnOutput,
    Duration,
    RemovalPolicy,
    Stack,
    aws_ec2 as ec2,
    aws_ecs as ecs,
    aws_logs as logs,
)
from constructs import Construct

CONTAINER_IMAGE = "public.ecr.aws/f5n8j7b0/montellanos/nginx:1.30-alpine3.25"
CONTAINER_PORT = 80


class EcsClusterStack(Stack):
    """Despliega un clúster ECS Fargate mínimo con una imagen de ECR Public."""

    def __init__(self, scope: Construct, construct_id: str, **kwargs) -> None:
        super().__init__(scope, construct_id, **kwargs)

        # VPC simple solo con subredes públicas y sin NAT Gateway para mantener
        # el despliegue rápido (~2 min) y el costo mínimo (~$0.012/hora).
        vpc = ec2.Vpc(
            self,
            "DemoVpc",
            max_azs=2,
            nat_gateways=0,
            subnet_configuration=[
                ec2.SubnetConfiguration(
                    name="Public",
                    subnet_type=ec2.SubnetType.PUBLIC,
                    cidr_mask=24,
                )
            ],
        )

        cluster = ecs.Cluster(
            self,
            "DemoEcsCluster",
            cluster_name="demo-fargate-cluster",
            vpc=vpc,
            container_insights_v2=ecs.ContainerInsights.ENABLED,
            enable_fargate_capacity_providers=True,
        )

        # Security Group del servicio: solo permite HTTP entrante (:80) y salida HTTPS (:443)
        # para descargar la imagen de ECR Public y enviar logs a CloudWatch.
        service_sg = ec2.SecurityGroup(
            self,
            "EcsServiceSecurityGroup",
            vpc=vpc,
            description="Permite trafico HTTP entrante al contenedor y salida HTTPS para ECR/Logs",
            allow_all_outbound=False,
        )
        service_sg.add_ingress_rule(
            peer=ec2.Peer.any_ipv4(),
            connection=ec2.Port.tcp(CONTAINER_PORT),
            description="HTTP entrante para pruebas de demo",
        )
        service_sg.add_egress_rule(
            peer=ec2.Peer.any_ipv4(),
            connection=ec2.Port.tcp(443),
            description="HTTPS saliente (pull de ECR Public y CloudWatch Logs)",
        )

        log_group = logs.LogGroup(
            self,
            "NginxLogGroup",
            log_group_name="/ecs/demo-fargate-nginx",
            retention=logs.RetentionDays.ONE_WEEK,
            removal_policy=RemovalPolicy.DESTROY,
        )

        # Tamaño mínimo soportado por AWS Fargate: 0.25 vCPU y 512 MiB de memoria.
        task_definition = ecs.FargateTaskDefinition(
            self,
            "NginxTaskDef",
            cpu=256,
            memory_limit_mib=512,
        )

        task_definition.add_container(
            "NginxContainer",
            image=ecs.ContainerImage.from_registry(CONTAINER_IMAGE),
            port_mappings=[
                ecs.PortMapping(
                    container_port=CONTAINER_PORT,
                    protocol=ecs.Protocol.TCP,
                )
            ],
            health_check=ecs.HealthCheck(
                # La imagen Alpine incluye wget (via busybox), no curl.
                command=[
                    "CMD-SHELL",
                    f"wget -q --spider http://localhost:{CONTAINER_PORT}/api/health || exit 1",
                ],
                interval=Duration.seconds(30),
                timeout=Duration.seconds(5),
                retries=3,
                start_period=Duration.seconds(10),
            ),
            logging=ecs.LogDrivers.aws_logs(
                stream_prefix="nginx",
                log_group=log_group,
            ),
        )

        service = ecs.FargateService(
            self,
            "NginxService",
            cluster=cluster,
            task_definition=task_definition,
            desired_count=1,
            min_healthy_percent=100,
            max_healthy_percent=200,
            assign_public_ip=True,
            vpc_subnets=ec2.SubnetSelection(subnet_type=ec2.SubnetType.PUBLIC),
            security_groups=[service_sg],
            circuit_breaker=ecs.DeploymentCircuitBreaker(rollback=True),
        )

        CfnOutput(
            self,
            "ClusterName",
            value=cluster.cluster_name,
            description="Nombre del cluster ECS creado",
        )
        CfnOutput(
            self,
            "ServiceName",
            value=service.service_name,
            description="Nombre del servicio Fargate",
        )
