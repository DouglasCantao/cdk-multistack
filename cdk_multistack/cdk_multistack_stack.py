from aws_cdk import (
    # Duration,
    Stack,
    RemovalPolicy,
    # aws_sqs as sqs,
)
from constructs import Construct
from aws_cdk import aws_s3 as s3

class CdkMultistackStack(Stack):

    # The Stack class doesn't know about our encrypt_bucket parameter,
    # so accept it separately and pass along any other keyword arguments.
    def __init__(self, scope: Construct, id: str, *, encrypt_bucket=False,
                 **kwargs) -> None:
        super().__init__(scope, id, **kwargs)

        # Add a Boolean property "encryptBucket" to the stack constructor.
        # If true, creates an encrypted bucket. Otherwise, the bucket is unencrypted.
        # Encrypted bucket uses KMS-managed keys (SSE-KMS).
        if encrypt_bucket:
            s3.Bucket(self, "CoolBucket",
                      encryption=s3.BucketEncryption.KMS_MANAGED,
                      removal_policy=RemovalPolicy.DESTROY)
        else:
            s3.Bucket(self, "CoolBucket",
                     removal_policy=RemovalPolicy.DESTROY)
