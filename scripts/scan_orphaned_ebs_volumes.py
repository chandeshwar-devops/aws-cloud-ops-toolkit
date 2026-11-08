import boto3
from botocore.exceptions import BotoCoreError, ClientError

def scan_orphaned_ebs_volumes(region_name="us-east-1"):
    """
    Scans for unattached (orphaned) EBS volumes in a specified AWS region.
    This operation is read-only and will not modify or delete any resources.
    """
    try:
        ec2 = boto3.client('ec2', region_name=region_name)
        
        # Filter strictly for volumes in the 'available' state (unattached)
        response = ec2.describe_volumes(
            Filters=[{'Name': 'status', 'Values': ['available']}]
        )
        
        orphaned_volumes = response.get('Volumes', [])
        print(f"[{region_name}] Total orphaned volumes found: {len(orphaned_volumes)}\n")
        
        for vol in orphaned_volumes:
            vol_id = vol['VolumeId']
            size = vol['Size']
            volume_type = vol['VolumeType']
            created = vol['CreateTime'].strftime('%Y-%m-%d %H:%M:%S')
            
            # Check for existing tags
            tags = {tag['Key']: tag['Value'] for tag in vol.get('Tags', [])}
            name_tag = tags.get('Name', 'N/A')
            
            print(f" -> Volume ID: {vol_id} | Name: {name_tag} | Size: {size}GB | Type: {volume_type} | Created: {created}")

    except (BotoCoreError, ClientError) as error:
        print(f"AWS Error in region {region_name}: {error}")

if __name__ == "__main__":
    scan_orphaned_ebs_volumes(region_name="ap-south-1")
