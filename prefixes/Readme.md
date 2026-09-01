## Create our bucket
```sh
aws s3 mb s3://ume-prefixes
```

## Create our folder
```sh
aws s3api put-object --bucket="ume-prefixes" --key="hello/"
```

## Create many folders

```sh
aws s3api put-object --bucket="ume-prefixes" --key="hello/" --body=""
```

## Try to reach limit

```sh
aws s3api put-object --bucket="ume-prefixes" --key=""
```