#!/usr/bin/env python3
import os

import aws_cdk as cdk

from cdk_multistack.cdk_multistack_stack import CdkMultistackStack


app = cdk.App()
CdkMultistackStack(app, "WestCdkStack",
    env=cdk.Environment(account=os.getenv('CDK_DEFAULT_ACCOUNT'), region=os.getenv('CDK_DEFAULT_REGION')),
    encrypt_bucket=False,
    )

CdkMultistackStack(app, "EastCdkStack",
    env=cdk.Environment(account=os.getenv('CDK_DEFAULT_ACCOUNT'), region="us-east-1"),
    encrypt_bucket=True,
    )

app.synth()
