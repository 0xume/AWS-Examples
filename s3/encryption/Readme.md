## Create a bucket

aws s3 mb s3://ume-encryption

## Create a file and put object with SSE-S3

echo "Hello World" > hello.txt
aws s3 cp hello.txt s3://ume-encryption

## Put object with encryption of SS3-KM5

aws s3api put-object \
--bucket ume-encryption \
--key hello.txt \
--body hello.txt \
--server-side-encryption "aws:kms" \
--ssekms-key-id "00000000-0000-0000-0000-000000000000"

## Put object with SSE-C

openssl rand -out ssec.key 32

aws s3 cp hello.txt s3://ume-encryption/hello.txt \
--sse-c AES256 \
--sse-c-key fileb://ssec.key
