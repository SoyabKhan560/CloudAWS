import boto3

s3 = boto3.client('s3')
response= s3.create_bucket(Bucket='soyab-2235000011')
print(response)