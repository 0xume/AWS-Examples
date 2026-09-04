## Create a bucket

aws s3 mb s3://ume-encryption-client

## Create a file

echo "Hello World" > hello.txt

## Run our SDK ruby script

bundle exec ruby encrypt.rb

## Cleanup

aws s3 rm s3://ume-encryption-client/hello.txt
aws s3 rb s3://ume-encryption-client