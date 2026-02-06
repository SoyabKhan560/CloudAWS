import boto3

s3 = boto3.client('s3')

# Step 2: Specify your bucket name
bucket_name = 'soyab-2235000011'  # Replace with your actual bucket name

# Step 3: List objects in the bucket
response = s3.list_objects_v2(Bucket=bucket_name)

# Step 4: Print object keys
if 'Contents' in response:
    print(f"Objects in bucket '{bucket_name}':")
    for obj in response['Contents']:
        print(f" - {obj['Key']}")
else:
    print(f"No objects found in bucket '{bucket_name}'.")