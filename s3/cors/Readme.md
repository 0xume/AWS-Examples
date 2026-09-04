## Create a bucket
```sh
aws s3 mb s3://ume-cors-examples
```
## Change block public access

aws s3api put-public-access-block \
--bucket ume-cors-examples \
--public-access-block-configuration '{"BlockPublicAcls": true, "IgnorePublicAcls": true, "BlockPublicPolicy": false, "RestrictPublicBuckets": false}'

## Create a bucket policy

aws s3api put-bucket-policy --bucket ume-cors-examples --policy file://policy.json

## Turn on static website hosting

aws s3api put-bucket-website --bucket ume-cors-examples --website-configuration file://website.json

## Upload our index.html file and include a resource that would be cross-origin

aws s3 cp index.html s3://ume-cors-examples

## View the website and see if it works

http://ume-cors-examples.s3-website.us-east-1.amazonaws.com

## Apply CORS policy