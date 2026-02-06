import boto3

# Create S3 client
s3 = boto3.client('s3')

try:

    response = s3.list_buckets()

    print("S3 Buckets in your AWS account:")
    for bucket in response['Buckets']:
        print(f" - {bucket['Name']}")
except Exception as e:
    print(" Error listing buckets:", e)