import unittest

import aws_cdk as cdk
from aws_cdk.assertions import Match, Template

from src.vpc_stack import VpcStack


class TestVpcStack(unittest.TestCase):
    def setUp(self):
        app = cdk.App(context={"branch": "test"})
        stack = VpcStack(app, "TestVpcStack", env=cdk.Environment(region="us-east-1"))
        self.template = Template.from_stack(stack)

    def test_vpc_created_with_correct_cidr(self):
        self.template.has_resource_properties(
            "AWS::EC2::VPC",
            {"CidrBlock": "10.0.0.0/16"},
        )

    def test_four_subnets_created(self):
        self.template.resource_count_is("AWS::EC2::Subnet", 4)

    def test_two_public_subnets(self):
        self.template.has_resource_properties(
            "AWS::EC2::Subnet",
            {"CidrBlock": "10.0.0.0/24", "MapPublicIpOnLaunch": True},
        )
        self.template.has_resource_properties(
            "AWS::EC2::Subnet",
            {"CidrBlock": "10.0.1.0/24", "MapPublicIpOnLaunch": True},
        )

    def test_two_private_subnets(self):
        self.template.has_resource_properties(
            "AWS::EC2::Subnet",
            {"CidrBlock": "10.0.2.0/24", "MapPublicIpOnLaunch": False},
        )
        self.template.has_resource_properties(
            "AWS::EC2::Subnet",
            {"CidrBlock": "10.0.3.0/24", "MapPublicIpOnLaunch": False},
        )

    def test_internet_gateway_created(self):
        self.template.resource_count_is("AWS::EC2::InternetGateway", 1)

    def test_nat_gateway_created(self):
        self.template.resource_count_is("AWS::EC2::NatGateway", 1)

    def test_elastic_ip_created(self):
        self.template.resource_count_is("AWS::EC2::EIP", 1)

    def test_branch_tag_applied(self):
        self.template.has_resource_properties(
            "AWS::EC2::VPC",
            {"Tags": Match.array_with([{"Key": "Branch", "Value": "test"}])},
        )

    def test_vpc_id_output(self):
        self.template.has_output("VpcId", {"Export": {"Name": "HfMlPlatformVpcId"}})

    def test_private_subnet_outputs(self):
        self.template.has_output("PrivateSubnetId1", {"Export": {"Name": "HfMlPlatformPrivateSubnetId1"}})
        self.template.has_output("PrivateSubnetId2", {"Export": {"Name": "HfMlPlatformPrivateSubnetId2"}})

    def test_public_subnet_outputs(self):
        self.template.has_output("PublicSubnetId1", {"Export": {"Name": "HfMlPlatformPublicSubnetId1"}})
        self.template.has_output("PublicSubnetId2", {"Export": {"Name": "HfMlPlatformPublicSubnetId2"}})
