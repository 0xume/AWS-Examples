# AWS examples

Working code for the SAA-C03 material — each folder is one idea, run from the CLI
and torn down afterwards. The notes in every folder are the exact commands, so a
folder doubles as a runbook.

## S3

| Folder | What it shows |
|---|---|
| `acls` | Object ownership and why `BlockPublicAcls` has to come off before an ACL does anything |
| `bucket-policy` | Resource policy on a bucket, applied from a JSON file |
| `encryption` | SSE-S3, SSE-KMS and SSE-C side by side — three different answers to "who holds the key" |
| `encryption-client` | Client-side encryption through the Ruby SDK, so the plaintext never leaves the machine |
| `checksums` | Upload with CRC32 and SHA1 integrity checks, and what S3 does with a mismatch |
| `etags` | What an ETag actually is, and when it stops being an MD5 |
| `metadata` | User metadata on an object |
| `prefixes` | Prefixes are not folders, and what "creating a folder" really writes |
| `cors` | Static website hosting plus a CORS policy, proving the cross-origin failure first |
| `change-storage-class` | Moving an object between storage classes |
| `bash-scripts` | Small wrappers around the common bucket and object operations |
| `sdk` | The same object operations from the Java and Ruby SDKs |

## The same bucket, four ways

`s3/iac` builds one S3 bucket with four different tools, which is the fastest way
to see what each of them actually costs you in verbosity and state handling:

```
s3/iac/terraform    HCL, local state
s3/iac/cfn          CloudFormation template
s3/iac/cdk          TypeScript, synthesises to CloudFormation
s3/iac/pulumi       general-purpose language, own state backend
```

## IAM and STS

`api/sts` creates a user with no permissions at all, then has it assume a role to
reach a bucket it could not otherwise touch. The point is the separation: the
credentials never gain permissions, the role does, and the user is only allowed to
ask for it.

## VPC

```
vpc/basics    VPC, subnets, route tables, internet gateway
vpc/nacl      network ACLs, and how they differ from security groups
```

The difference worth remembering: a security group is stateful and attaches to an
instance, a NACL is stateless and attaches to a subnet, so a NACL needs the return
traffic allowed explicitly.

## Running any of this

You need your own credentials and your own bucket names — every name in these
notes is taken. Each folder's notes end with the teardown commands; S3 buckets and
VPC resources both cost money if left behind.

Account ids, KMS key ids and bucket names in the notes are placeholders.
