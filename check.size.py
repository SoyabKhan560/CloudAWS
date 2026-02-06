import boto3

s3 = boto3.client('s3')

def lambda_handler(event, context):
    size = s3.head_object(
        Bucket=event['bucket'],
        Key=event['soyab.txt']
    )['ContentLength']
    return {'SizeBytes': size}
