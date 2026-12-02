
import boto3
import csv

# Configuration
REGION = "us-east-1"
GP3_PRICE_PER_GIB = 0.08

ec2 = boto3.client("ec2", region_name=REGION)

# Get EC2 instance states and names
response = ec2.describe_instances()

instance_details = {}

print("\nEC2 INSTANCE INVENTORY")
print("-" * 60)

for reservation in response["Reservations"]:
    for instance in reservation["Instances"]:

        instance_id = instance["InstanceId"]
        state = instance["State"]["Name"]

        name = "Unknown"
        for tag in instance.get("Tags", []):
            if tag["Key"] == "Name":
                name = tag["Value"]

        instance_details[instance_id] = {
            "name": name,
            "state": state
        }

        print(f"{name}: {state}")

# Get EBS volumes
response = ec2.describe_volumes()

rows = []
total_storage = 0
stopped_storage = 0
unattached_storage = 0

print("\nEBS RESOURCE ANALYSIS")
print("-" * 60)

for volume in response["Volumes"]:

    volume_id = volume["VolumeId"]
    size = volume["Size"]
    volume_type = volume["VolumeType"]
    volume_state = volume["State"]

    total_storage += size

    attached_instance = "None"
    instance_name = "None"
    instance_state = "None"

    if volume["Attachments"]:
        attachment = volume["Attachments"][0]
        instance_id = attachment["InstanceId"]

        details = instance_details.get(instance_id, {})

        attached_instance = instance_id
        instance_name = details.get("name", "Unknown")
        instance_state = details.get("state", "unknown")

    # Estimate monthly storage cost
    if volume_type == "gp3":
        monthly_cost = size * GP3_PRICE_PER_GIB
    else:
        monthly_cost = 0

    recommendation = "No immediate action"

    if volume_state == "available":
        recommendation = "Review unattached volume"
        unattached_storage += size

    elif instance_state == "stopped":
        recommendation = "Review storage attached to stopped instance"
        stopped_storage += size

    print(f"\nVolume: {volume_id}")
    print(f"Size: {size} GiB")
    print(f"Type: {volume_type}")
    print(f"Attached instance: {instance_name}")
    print(f"Instance state: {instance_state}")
    print(f"Estimated monthly cost: ${monthly_cost:.2f}")
    print(f"Recommendation: {recommendation}")

    rows.append([
        volume_id,
        size,
        volume_type,
        volume_state,
        attached_instance,
        instance_name,
        instance_state,
        round(monthly_cost, 2),
        recommendation
    ])

# Export inventory to CSV
with open("reports/resource_report.csv", "w", newline="") as file:

    writer = csv.writer(file)

    writer.writerow([
        "Volume ID",
        "Size GiB",
        "Volume Type",
        "Volume State",
        "Attached Instance ID",
        "Instance Name",
        "Instance State",
        "Estimated Monthly Cost USD",
        "Recommendation"
    ])

    writer.writerows(rows)

# Final summary
total_gp3_cost = sum(row[7] for row in rows)

print("\nFINOPS RESOURCE SUMMARY")
print("=" * 60)
print(f"Total EBS storage: {total_storage} GiB")
print(f"Storage attached to stopped instances: {stopped_storage} GiB")
print(f"Unattached storage: {unattached_storage} GiB")
print(f"Estimated monthly gp3 cost: ${total_gp3_cost:.2f}")

print("\nCSV report saved: reports/resource_report.csv")
print("No AWS resources were modified or deleted.")

