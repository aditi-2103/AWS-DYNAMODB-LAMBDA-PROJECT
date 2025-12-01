import json
import boto3

def lambda_handler(event, context):
    print(event["message"])

    # Establish a connection to DynamoDB
    client = boto3.resource('dynamodb', region_name='us-east-1')
    table = client.Table('learners')

    items_to_insert = {
        'learner_id': '1',
        'learner_name': 'John',
        'learner_location': 'Pune'
    }

    try:
        # Insert the item into the DynamoDB table
        response = table.put_item(Item=items_to_insert)

        return {
            'statusCode': 200,
            'body': json.dumps("Items inserted successfully")
        }

    except Exception as e:
        return {
            'statusCode': 500,
            'body': json.dumps(str(e))
        }
