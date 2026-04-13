import aws_cdk as cdk
from src.vpc_stack import VpcStack

app = cdk.App()

VpcStack(
    app,
    "HfMlPlatformVpcStack",
    env=cdk.Environment(region="us-east-1"),
)

app.synth()
