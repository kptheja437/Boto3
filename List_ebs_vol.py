import boto3

# Create EC2 client
ec2 = boto3.client('ec2')

# Describe all volumes
response = ec2.describe_volumes()

print("EBS Volumes:")
for volume in response['Volumes']:
    volume_id = volume['VolumeId']
    size = volume['Size']  # in GiB
    vtype = volume['VolumeType']
    state = volume['State']
    encrypted = volume['Encrypted']
    iops = volume.get('Iops', "N/A")  # Some volume types don't use IOPS

    print(f"ID: {volume_id}, Type: {vtype}, Size: {size} GiB, State: {state}, Encrypted: {encrypted}, IOPS: {iops}")