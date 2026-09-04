
# Create a user with no permissions

We need to create a new user and generate out access keys

aws iam create-user --user-name sts-slave
aws iam create-access-key --user-name sts-slave --output table

## Test who you are

aws sts get-caller-identity --profile sts

## Copy the access key and secret here

aws configure 

## Create a role

We need to create a role that will access a new resource

chmod u+x deploy
./deploy

## Use new user credentials and assume role

aws iam put-user-policy \
--user-name sts-slave \ 
--policy-name StsAssumePolicy \
--policy-document 

aws sts assume-role \
--role-arn arn:aws:iam::111122223333:role/ume-sts-stack-StsRole-VgUPfpbtzgmG \
--role-session-name s3-access-ume \
--profile file://profile.json

## Cleanup 

Tear down your cloudformation via the AWS Management Console

aws iam delete-user-policy --user-name sts-my-slave --policy-name StsAssumeRole
aws iam delete-access-key --access-key-id AKIDPMS9RO4H3FEXAMPLE --user-name Bob
aws iam delete-user --user-name sts-my-slave