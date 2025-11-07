import boto3
from botocore.exceptions import ClientError, NoCredentialsError
import sys

# Configuration
REGION = "ap-south-1"
INSTANCE_ID = "i-0ec5a9ea6652437c8"

def start_instance(ec2_client, instance_id):
    """Start an EC2 instance"""
    try:
        print(f"Starting instance {instance_id}...")
        response = ec2_client.start_instances(InstanceIds=[instance_id])
        current_state = response['StartingInstances'][0]['CurrentState']['Name']
        print(f"Start request sent successfully!")
        print(f"   Current state: {current_state}")
        return True
    except ClientError as e:
        print(f" Error starting instance: {e.response['Error']['Message']}")
        return False

def stop_instance(ec2_client, instance_id):
    """Stop an EC2 instance"""
    try:
        print(f"Stopping instance {instance_id}...")
        response = ec2_client.stop_instances(InstanceIds=[instance_id])
        current_state = response['StoppingInstances'][0]['CurrentState']['Name']
        print(f" Stop request sent successfully!")
        print(f"   Current state: {current_state}")
        return True
    except ClientError as e:
        print(f" Error stopping instance: {e.response['Error']['Message']}")
        return False

def get_instance_status(ec2_client, instance_id):
    """Get current status of the instance"""
    try:
        response = ec2_client.describe_instances(InstanceIds=[instance_id])
        state = response['Reservations'][0]['Instances'][0]['State']['Name']
        return state
    except ClientError as e:
        print(f" Error getting instance status: {e.response['Error']['Message']}")
        return None

def main():
    # Initialize EC2 client
    try:
        ec2 = boto3.client('ec2', region_name=REGION)
        print(f" Connected to AWS region: {REGION}")
        
        # Check current instance status
        current_status = get_instance_status(ec2, INSTANCE_ID)
        if current_status:
            print(f" Current instance status: {current_status}")
        
    except NoCredentialsError:
        print(" AWS credentials not found!")
        print("\nPlease configure AWS credentials using one of these methods:")
        print("1. Run: aws configure")
        print("2. Set environment variables: AWS_ACCESS_KEY_ID and AWS_SECRET_ACCESS_KEY")
        print("3. Create ~/.aws/credentials file")
        sys.exit(1)
    except Exception as e:
        print(f" Error connecting to AWS: {str(e)}")
        sys.exit(1)

    # Menu
    print("\n" + "="*50)
    print("EC2 Instance Manager")
    print("="*50)
    print("1. Start EC2 instance")
    print("2. Stop EC2 instance")
    print("3. Check instance status")
    print("4. Exit")
    print("="*50)
    
    choice = input("Enter your choice (1-4): ").strip()

    if choice == "1":
        start_instance(ec2, INSTANCE_ID)
    elif choice == "2":
        stop_instance(ec2, INSTANCE_ID)
    elif choice == "3":
        status = get_instance_status(ec2, INSTANCE_ID)
        if status:
            print(f" Instance status: {status}")
    elif choice == "4":
        print(" Exiting...")
        sys.exit(0)
    else:
        print(" Invalid input. Please enter a number between 1 and 4.")

if __name__ == "__main__":
    main()