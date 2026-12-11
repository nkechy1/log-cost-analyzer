import csv
# Read the billing CSV file
def read_billing(filename):
    billing_records = []

    with open(filename, "r", newline="", encoding="utf-8-sig") as file:

        # Ignore empty lines
        lines = (line for line in file if line.strip())

        reader = csv.DictReader(lines)

        # Clean column names
        reader.fieldnames = [
            name.strip() for name in reader.fieldnames
        ]

        for row in reader:

            # Remove spaces from column names and values
            row = {
                key.strip(): value.strip()
                for key, value in row.items()
                if key is not None and value is not None
            }

            row["cost"] = float(row["cost"])
            row["budget"] = float(row["budget"])

            billing_records.append(row)

    return billing_records
