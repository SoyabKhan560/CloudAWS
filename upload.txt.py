import boto3

s3 = boto3.client('s3')

# Upload text directly
s3.put_object(
    Bucket='1-st-original-program',
    Key='Diwakar.txt', 
    Body="{1:'Hello'}" )

print("Text uploaded successfully!")