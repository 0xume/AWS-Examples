## Create a bucket

aws s3 mb s3://ume-bucket-policy

## Create bucket policy

aws s3api put-bucket-policy --bucket ume-bucket-policy --policy file://policy.json

## Cleanup

aws s3 rb s3://ume-bucket-policy