import boto3

s3 = boto3.client('s3')

s3.download_file(
    'salesanalyticsprocessed',       # your processed bucket
    'cleaned_sales.csv',             # your cleaned file
    'cleaned_sales.csv'              # local save name
)

print("File downloaded successfully!")

