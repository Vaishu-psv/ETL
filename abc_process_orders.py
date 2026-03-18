import json, boto3, base64

s3 = boto3.client('s3')

def lambda_handler(event, context):
    
    if 'Records' not in event:
        print("Invalid event:", event)
        return

    for record in event['Records']:
        if 'kinesis' not in record:
            continue
        
        payload = json.loads(
            base64.b64decode(record['kinesis']['data'])
        )

        total = payload['quantity'] * payload['price']

        output = {
            "order_id": payload['order_id'],
            "product": payload['product'],
            "quantity": payload['quantity'],
            "total_sales": total,
            "order_date": payload['order_time'].split("T")[0]
        }

        s3.put_object(
            Bucket='processed-abc-sales-data',
            Key=f"{payload['order_id']}.json",
            Body=json.dumps(output)
        )