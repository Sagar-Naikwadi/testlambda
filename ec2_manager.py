import boto3
import os

ec2 = boto3.client("ec2")

AMI_ID = os.environ.get("AMI_ID")
INSTANCE_PROFILE = os.environ.get("INSTANCE_PROFILE")

def launch_ec2(payload):
    response = ec2.run_instances(
        ImageId=AMI_ID,
        InstanceType=payload["instance_type"],
        KeyName=payload["key_name"],
        SubnetId=payload["subnet_id"],
        SecurityGroupIds=[payload["security_group_id"]],
        MinCount=1,
        MaxCount=1,
        IamInstanceProfile={
            "Name": INSTANCE_PROFILE
        },
        TagSpecifications=[
            {
                "ResourceType": "instance",
                "Tags": [
                    {"Key": "Name", "Value": "Lambda-Created-EC2"},
                    {"Key": "CreatedBy", "Value": "Lambda"},
                ]
            }
        ]
    )

    instance = response["Instances"][0]

    return {
        "instance_id": instance["InstanceId"],
        "state": instance["State"]["Name"]
    }
