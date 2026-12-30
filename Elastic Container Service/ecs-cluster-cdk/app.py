#!/usr/bin/env python3
"""Punto de entrada de la aplicación AWS CDK para el clúster ECS Fargate."""

import os

import aws_cdk as cdk

from infrastructure.ecs_cluster_stack import EcsClusterStack

app = cdk.App()

EcsClusterStack(
    app,
    "EcsFargateDemoStack",
    env=cdk.Environment(
        account=os.getenv("CDK_DEFAULT_ACCOUNT"),
        region=os.getenv("CDK_DEFAULT_REGION"),
    ),
    description="Demo mínimo de clúster ECS Fargate con ALB y Security Groups en CDK Python",
)

app.synth()
