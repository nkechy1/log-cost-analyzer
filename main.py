
import sys
import csv
import json

from tabulate import tabulate

from parsers import read_logs, read_billing

from report import (
    count_service_logs,
    calculate_team_costs,
    find_busiest_minute,
    create_csv_rows
)


# MAIN PROGRAM
def main():

    # Check command-line arguments
    if len(sys.argv) != 3:
        print("Usage: python main.py app.log billing.csv")
        sys.exit(1)

    log_file = sys.argv[1]
    billing_file = sys.argv[2]

    # Read input files
    try:
        logs, malformed_count = read_logs(log_file)
        billing_records = read_billing(billing_file)

    except FileNotFoundError as error:
        print(f"Error: Input file not found: {error.filename}")
        sys.exit(1)

    # Analyze log information
    service_counts = count_service_logs(logs)

    # Analyze billing information
    team_costs = calculate_team_costs(billing_records)

    # Find busiest minute
    busiest_minute, busiest_count = find_busiest_minute(logs)

    # Display service report
    print("\nSERVICE LOG REPORT")

    service_table = []

    for service in sorted(service_counts):
        counts = service_counts[service]

        service_table.append([
            service,
            counts["ERROR"],
            counts["WARNING"]
        ])

    print(tabulate(
        service_table,
        headers=["Service", "ERROR", "WARNING"],
        tablefmt="grid"
    ))

    # Display billing report
    print("\nTEAM BILLING REPORT")

    billing_table = []

    for team in sorted(team_costs):
        values = team_costs[team]

        billing_table.append([
            team,
            f'{values["total_cost"]:.2f}',
            f'{values["total_budget"]:.2f}',
            "Yes" if values["over_budget"] else "No"
        ])

    print(tabulate(
        billing_table,
        headers=[
            "Team",
            "Total Cost",
            "Total Budget",
            "Over Budget?"
        ],
        tablefmt="grid"
    ))

    # Display malformed log count
    print(f"\nMalformed log lines skipped: {malformed_count}")

    # Display busiest minute
    print(
        f"Busiest minute: {busiest_minute} "
        f"({busiest_count} entries)"
    )

    # Prepare JSON report
    report_data = {
        "service_logs": service_counts,
        "team_billing": team_costs,
        "malformed_log_lines_skipped": malformed_count,
        "busiest_minute": {
            "time": busiest_minute,
            "entries": busiest_count
        }
    }

    # Save JSON report
    with open("report.json", "w") as file:
        json.dump(report_data, file, indent=4)

    # Save CSV report
    csv_rows = create_csv_rows(
        service_counts,
        team_costs
    )

    fieldnames = [
        "report_type",
        "name",
        "error_count",
        "warning_count",
        "total_cost",
        "total_budget",
        "over_budget"
    ]

    with open("report.csv", "w", newline="") as file:

        writer = csv.DictWriter(
            file,
            fieldnames=fieldnames
        )

        writer.writeheader()
        writer.writerows(csv_rows)

    print("\nReports saved successfully!")
    print("report.json")
    print("report.csv")


if __name__ == "__main__":
    main()
