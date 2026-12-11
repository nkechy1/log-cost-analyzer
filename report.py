
from collections import defaultdict, Counter


# Count ERROR and WARNING messages for each service
def count_service_logs(logs):

    service_counts = defaultdict(
        lambda: {"ERROR": 0, "WARNING": 0}
    )

    for log in logs:
        level = log["level"]
        service = log["service"]

        if level in ["ERROR", "WARNING"]:
            service_counts[service][level] += 1

    return dict(service_counts)


# Calculate total cost and budget for each team
def calculate_team_costs(records):

    team_totals = defaultdict(
        lambda: {"total_cost": 0.0, "total_budget": 0.0}
    )

    for record in records:
        team = record["team"]

        team_totals[team]["total_cost"] += record["cost"]
        team_totals[team]["total_budget"] += record["budget"]

    results = {}

    for team, values in team_totals.items():

        cost = round(values["total_cost"], 2)
        budget = round(values["total_budget"], 2)

        results[team] = {
            "total_cost": cost,
            "total_budget": budget,
            "over_budget": cost > budget
        }

    return results


# Find the busiest minute (stretch goal)
def find_busiest_minute(logs):

    minute_counts = Counter()

    for log in logs:
        minute = log["date"] + " " + log["time"][:5]
        minute_counts[minute] += 1

    if not minute_counts:
        return None, 0

    busiest = minute_counts.most_common(1)[0]

    return busiest[0], busiest[1]


# Prepare one combined CSV report
def create_csv_rows(service_counts, team_costs):

    rows = []

    for service, counts in service_counts.items():

        rows.append({
            "report_type": "service",
            "name": service,
            "error_count": counts["ERROR"],
            "warning_count": counts["WARNING"],
            "total_cost": "",
            "total_budget": "",
            "over_budget": ""
        })

    for team, values in team_costs.items():

        rows.append({
            "report_type": "team",
            "name": team,
            "error_count": "",
            "warning_count": "",
            "total_cost": values["total_cost"],
            "total_budget": values["total_budget"],
            "over_budget": "Yes" if values["over_budget"] else "No"
        })

    return rows
