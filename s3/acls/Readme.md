## Create a new bucket

```sh
aws s3api create-bucket --bucket ume-acl-example --region us-east-1
```

## Turn off Block Public Access for ACLs

```sh
aws s3api put-public-access-block \
--bucket ume-acl-example \
--public-access-block-configuration "BlockPublicAcls=false,IgnorePublicAcls=false,BlockPublicPolicy=true,RestrictPublicBuckets=true"
```

```sh
aws s3api get-public-access-block --bucket ume-acl-example
```

## Change Bucket Ownership

```sh
aws s3api put-bucket-ownership-controls \
--bucket ume-acl-example \
--ownership-controls="Rules=[{ObjectOwnership=BucketOwnerPreferred}]"
```

## ALCs can be changed though Console

## Remove bucket

aws s3 rm s3://ume-acl-example/hello.txt
aws s3 rb s3://ume-acl-example