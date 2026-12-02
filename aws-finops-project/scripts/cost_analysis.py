
import boto3
import csv
from datetime import datetime, timedelta

# Connect to AWS Cost Explorer
client = boto3.client("ce", region_name="us-east-1")

# Define reporting period
end_date = datetime.today().date()
start_date = end_date - timedelta(days=90)

# Request cost data
response = client.get_cost_and_usage(
    TimePeriod={
        "Start": start_date.strftime("%Y-%m-%d"),
        "End": end_date.strftime("%Y-%m-%d")
    },
    Granularity="MONTHLY",
    Metrics=["UnblendedCost"],
    GroupBy=[
        {"Type": "DIMENSION", "Key": "SERVICE"}
    ]
)

# Collect results, including additional pages
rows = []

while True:
    for month in response["ResultsByTime"]:
        month_name = month["TimePeriod"]["Start"]

        for group in month["Groups"]:
            service = group["Keys"][0]
            metric = group["Metrics"]["UnblendedCost"]

            amount = float(metric["Amount"])
            unit = metric["Unit"]

            rows.append([
                month_name,
                service,
                round(amount, 4),
                unit
            ])

    token = response.get("NextPageToken")
    if not token:
        break

    response = client.get_cost_and_usage(
        TimePeriod={
            "Start": start_date.strftime("%Y-%m-%d"),
            "End": end_date.strftime("%Y-%m-%d")
        },
        Granularity="MONTHLY",
        Metrics=["UnblendedCost"],
        GroupBy=[
            {"Type": "DIMENSION", "Key": "SERVICE"}
        ],
        NextPageToken=token
    )

# Export results to CSV
with open("reports/cost_report.csv", "w", newline="") as file:
    writer = csv.writer(file)

    writer.writerow([
        "Month",
        "AWS Service",
        "Cost",
        "Currency"
    ])

    writer.writerows(rows)

# Analyze total cost by AWS service
service_totals = {}

for row in rows:
    service = row[1]
    cost = row[2]

    service_totals[service] = service_totals.get(service, 0) + cost

# Display services from highest to lowest cost
print("\nAWS COST ANALYSIS")
print("-" * 40)

for service, cost in sorted(
    service_totals.items(),
    key=lambda item: item[1],
    reverse=True
):
    print(f"{service}: {cost:.2f}")
