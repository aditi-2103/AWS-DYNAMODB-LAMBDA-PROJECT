# AWS-DYNAMODB-LAMBDA-PROJECT

DynamoDB + Lambda + IAM Serverless Project. Serverless Data Workflow using AWS DynamoDB, Lambda ; IAM


This project demonstrates a fully serverless architecture using AWS Lambda, DynamoDB, and IAM.

The system automatically processes requests without managing any servers.

📌Project Overview:

The goal is to create a Lambda function that can:

*Read from DynamoDB

*Write to DynamoDB

*Run backend logic event-driven using AWS services

Perfect example of modern serverless backend development.


🏗️ Architecture:

                           +------------------------+
                          |         User           |
                          |  (Frontend / Service)  |
                          +-----------+------------+
                                      |
                                      v
                         HTTPS / API Call (Trigger)
                                      |
                                      v
                        +-------------+-------------+
                        |          AWS Lambda        |
                        | (Reads/Writes DynamoDB)    |
                        +-------------+--------------+
                                      |
                           IAM Role with Policies:
                       - dynamodb:GetItem
                       - dynamodb:PutItem
                       - dynamodb:Scan
                                      |
                                      v
                        +-------------+--------------+
                        |        Amazon DynamoDB      |
                        |     (NoSQL Database Table)  |
                        +------------------------------+

🔧 Technologies Used:

*AWS Lambda

*AWS DynamoDB

*AWS IAM

*Python (or Node.js)

*CloudWatch Logs


🚀 Setup Instructions:

1️⃣ Create a DynamoDB Table

1.Go to AWS Console → DynamoDB → Create Table

2.Set:

*Table name: learnersTable

*Partition key: learnersId (String)

3.Keep everything else default (free-tier eligible)

4.Create table.

<img width="1366" height="662" alt="dynamodb" src="https://github.com/user-attachments/assets/86e87fd6-0a58-4e89-999f-d078a5ff0deb" />



2️⃣ Create IAM Role for Lambda

1.Go to IAM → Roles → Create Role

2.Select:

*Trusted entity: Lambda

3.Attach policies:

*AmazonDynamoDBFullAccess (for testing)

*CloudWatchLogsFullAccess

4.Create role → name it: lambda-to-access-dynamodb.

<img width="1366" height="662" alt="roles" src="https://github.com/user-attachments/assets/129a227e-b572-46b4-8442-ea4236bf6e20" />




3️⃣ Create Lambda Function:

1.Go to AWS Lambda → Create Function

2.Choose:

*Runtime: Python 3.11 

*Permissions: Use existing role → lambda-dynamo-role

3.Create function.



4️⃣ Add Lambda Code.

The required python file is added.

<img width="1366" height="662" alt="lambda" src="https://github.com/user-attachments/assets/01ee2ca0-01ec-4156-a63d-395103df0a26" />



5️⃣ Test the Function

Use the Test section in Lambda and input:

{
  "userId": "1",
  "name": "john"
}

Expected Output:

status: success

message: User added

<img width="1366" height="662" alt="lambda1" src="https://github.com/user-attachments/assets/f711890f-aacd-4983-aca4-0be5b0386341" />



6️⃣ Verify DynamoDB Entry

Go to:

DynamoDB → Tables → learnersTable → Explore Table Items

You will see the added items there.


🔍 Monitoring:

Check your logs:

AWS Console → CloudWatch → Logs → Log groups → /aws/lambda/<function>


📝 Conclusion:

This project gave me experience in:

*Serverless architecture

*IAM security & permissions

*NoSQL database operations

*Event-driven cloud workflows.
