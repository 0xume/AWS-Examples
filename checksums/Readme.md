## Create a new s3 bucket

``` sh
aws s3 mb s3://ume-checksums-examples
```

## Create a file that will do a checksum on

```sh
echo "Hello Mars" > myfile.txt
```

## Get a checksum of a file for md5

```sh
md5sum myfile.txt
```

# 39fbf0bd5f9a3029e2e61780a521c87f  myfile.txt

## Upload our S3 file to s3

```sh
aws s3 cp myfile.txt s3://ume-checksum-examples
aws s3api put-object \
--bucket="ume-checksums-examples" \
--key="myfilecrc32.txt"\
--body="myfile.txt" \
---checksum-algorithm='CRC32' \
--checksum-crc32="89973562"
```

## Lets upload a file with a different kind of checksum

```sh
rhash --crc32 --simple myfile.txt

aws s3api put-object \
--bucket="ume-checksums-examples" \
--key="myfilesha1.txt" \
--body="myfile.txt" \
--checksum-algorithm='SHA1' \
--checksum-sha1="MDNjMzg0NzdmNGQ0YmM0MGRhMWQ2MTJjYTY3MTMxNWYyNDRmMWJjZgo="

cksum -o 3 -b yourfile.txt
```