echo "Hello Pluto!" > hello.txt

## Create bucket 

aws s3 mb s3://ume-metadata

## Upload file with metadata

aws s3api put-object --bucket ume-metadata --key planet.txt --metadata Planet=Pluto --body hello.txt

## Cleanup 

aws s3 rm s3://ume-metadata/planet.txt
aws s3 rb s3://ume-metadata