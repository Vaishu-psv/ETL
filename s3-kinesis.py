

import json, boto3

s3 = boto3.client('s3')
kinesis = boto3.client('kinesis')

def lambda_handler(event, context):
    
    if 'Records' not in event:
        print("Invalid event structure:", event)
        return
    
    for record in event['Records']:
        if 's3' not in record:
            continue
        
        bucket = record['s3']['bucket']['name']
        key = record['s3']['object']['key']
        
        file = s3.get_object(Bucket=bucket, Key=key)
        data = json.loads(file['Body'].read())
        
        for order in data:
            kinesis.put_record(
                StreamName='abc-sales-stream',
                Data=json.dumps(order),
                PartitionKey=order['order_id']
            )