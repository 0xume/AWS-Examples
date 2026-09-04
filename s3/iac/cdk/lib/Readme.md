## Create a bucket

aws s3 mb s3://ume-class-change

## Create a file

echo "Hello World" > hello.txt
aws s3 cp hello.txt s3://ume-class-change --storage-class STANDARD_IA

## Cleanup

aws s3 rm s3://ume-class-change/hello.txt
aws s3 rb s3://ume-class-change