# CDK Multistack Project

This project demonstrates how to deploy multiple CDK stacks from a single application, each with different configurations.

## Project Overview

This CDK application creates two separate stacks that deploy S3 buckets in different AWS regions with different encryption settings.

## Project Structure

### `app.py`

The main entry point that defines and instantiates multiple stacks:

- **WestCdkStack**: Deployed to the default AWS region (from `CDK_DEFAULT_REGION` environment variable) with an unencrypted S3 bucket
- **EastCdkStack**: Deployed to `us-east-1` region with a KMS-encrypted S3 bucket

Both stacks use the same account (from `CDK_DEFAULT_ACCOUNT` environment variable) but can be configured with different regions and encryption settings.

### `cdk_multistack/cdk_multistack_stack.py`

Defines the `CdkMultistackStack` class that creates an S3 bucket with configurable encryption:

- **`encrypt_bucket` parameter**: A boolean flag that determines whether the bucket should be encrypted
  - If `True`: Creates an S3 bucket with KMS-managed encryption (SSE-KMS)
  - If `False`: Creates an unencrypted S3 bucket
- Both bucket configurations use `RemovalPolicy.DESTROY` to allow easy cleanup during development

## Usage

Deploy all stacks:

```bash
cdk deploy --all
```

Deploy a specific stack:

```bash
cdk deploy WestCdkStack
cdk deploy EastCdkStack
```

List all stacks:

```bash
cdk ls
```

