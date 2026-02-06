import boto3

s3 = boto3.client('s3')

bucket_name = 'gla-noida-second-year'

s3.put_object(
    Bucket=bucket_name,
    Key='soyab.txt',
    Body='Hello from boto3! File upload ho gayi.'
)

print(f",'greeting.txt' upload ho gayi bucket '{bucket_name}' mein.")