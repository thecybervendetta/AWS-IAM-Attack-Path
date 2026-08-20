import boto3
import os

def handler(event, context):
    s3 = boto3.client('s3')
    bucket = os.environ['TARGET_BUCKET']
    key = 'synthetic/crown-jewel.txt'
    response = s3.get_object(Bucket=bucket, Key=key)
    secret = response['Body'].read().decode('utf-8')
    print(f"CROWN_JEWEL_RETRIEVED: {secret}")
    return {'statusCode': 200, 'secret': secret}
