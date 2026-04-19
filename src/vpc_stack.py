import aws_cdk as cdk
import aws_cdk.aws_ec2 as ec2
from constructs import Construct


class VpcStack(cdk.Stack):
    def __init__(self, scope: Construct, construct_id: str, **kwargs):
        super().__init__(scope, construct_id, **kwargs)

        branch = self.node.try_get_context("branch") or "unknown"

        self.vpc = ec2.Vpc(
            self,
            "HfMlPlatformVpc",
            ip_addresses=ec2.IpAddresses.cidr("10.0.0.0/16"),
            max_azs=2,
            nat_gateways=1,
            subnet_configuration=[
                ec2.SubnetConfiguration(
                    name="Public",
                    subnet_type=ec2.SubnetType.PUBLIC,
                    cidr_mask=24,
                ),
                ec2.SubnetConfiguration(
                    name="Private",
                    subnet_type=ec2.SubnetType.PRIVATE_WITH_EGRESS,
                    cidr_mask=24,
                ),
            ],
        )

        cdk.Tags.of(self.vpc).add("Project", "hf-ml-platform")
        cdk.Tags.of(self.vpc).add("ManagedBy", "cdk")
        cdk.Tags.of(self.vpc).add("Branch", branch)

        cdk.CfnOutput(self, "VpcId", value=self.vpc.vpc_id, export_name="HfMlPlatformVpcId")

        for i, subnet in enumerate(self.vpc.private_subnets):
            cdk.CfnOutput(
                self,
                f"PrivateSubnetId{i + 1}",
                value=subnet.subnet_id,
                export_name=f"HfMlPlatformPrivateSubnetId{i + 1}",
            )

        for i, subnet in enumerate(self.vpc.public_subnets):
            cdk.CfnOutput(
                self,
                f"PublicSubnetId{i + 1}",
                value=subnet.subnet_id,
                export_name=f"HfMlPlatformPublicSubnetId{i + 1}",
            )
