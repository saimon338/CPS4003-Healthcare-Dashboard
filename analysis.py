
from collections import Counter
from statistics import mean, median

from data_loader import load_healthcare_data


# ==========================================
# SECTION 1: BASIC PATIENT STATISTICS
# ==========================================

def get_record_count(records):
    return len(records)


def get_age_statistics(records):
    ages = [record["Age"] for record in records]

    if not ages:
        return None

    return {
        "minimum": min(ages),
        "maximum": max(ages),
        "average": mean(ages),
        "median": median(ages)
    }


def get_frequency(records, column):
    counts = Counter()

    for record in records:
        value = record.get(column)

        if value is not None and value != "":
            counts[value] += 1

    return dict(counts)


# ==========================================
# SECTION 2: BILLING STATISTICS
# ==========================================

def get_billing_statistics(records):
    amounts = [
        record["Billing Amount"]
        for record in records
    ]

    if not amounts:
        return None

    return {
        "total": sum(amounts),
        "average": mean(amounts),
        "median": median(amounts),
        "minimum": min(amounts),
        "maximum": max(amounts)
    }


# ==========================================
# SECTION 3: PATIENT SEARCH
# ==========================================

def search_patients(records, search_term):
    search_term = search_term.strip().casefold()

    if not search_term:
        return []

    matches = []

    for record in records:
        patient_name = record["Name"].casefold()

        if search_term in patient_name:
            matches.append(record)

    return matches


# ==========================================
# SECTION 4: LENGTH OF HOSPITAL STAY
# ==========================================

def calculate_length_of_stay(record):
    admission = record["Date of Admission"]
    discharge = record["Discharge Date"]

    days = (discharge - admission).days

    if days < 0:
        return None

    return days


def get_length_of_stay_statistics(records):
    stays = []

    for record in records:
        days = calculate_length_of_stay(record)

        if days is not None:
            stays.append(days)

    if not stays:
        return None

    return {
        "minimum": min(stays),
        "maximum": max(stays),
        "average": mean(stays),
        "median": median(stays),
        "valid_records": len(stays)
    }


# ==========================================
# SECTION 5: COMPARE LENGTH OF STAY
# ==========================================

def compare_length_of_stay(records, column):
    groups = {}

    for record in records:
        category = record.get(column)
        days = calculate_length_of_stay(record)

        if category is None or days is None:
            continue

        if category not in groups:
            groups[category] = []

        groups[category].append(days)

    results = {}

    for category, stays in groups.items():
        results[category] = {
            "count": len(stays),
            "average_days": mean(stays),
            "median_days": median(stays)
        }

    return results


# ==========================================
# SECTION 6: COMPARE BILLING
# ==========================================

def compare_billing(records, column):
    groups = {}

    for record in records:
        category = record.get(column)
        amount = record.get("Billing Amount")

        if category is None or amount is None:
            continue

        if category not in groups:
            groups[category] = []

        groups[category].append(amount)

    results = {}

    for category, amounts in groups.items():
        results[category] = {
            "count": len(amounts),
            "total": sum(amounts),
            "average": mean(amounts)
        }

    return results


# ==========================================
# SECTION 7: BILLING PER DAY
# ==========================================

def calculate_billing_per_day(record):
    days = calculate_length_of_stay(record)

    if days is None or days == 0:
        return None

    amount = record["Billing Amount"]

    return amount / days


def get_billing_per_day_statistics(records):
    daily_amounts = []

    for record in records:
        amount = calculate_billing_per_day(record)

        if amount is not None:
            daily_amounts.append(amount)

    if not daily_amounts:
        return None

    return {
        "average": mean(daily_amounts),
        "median": median(daily_amounts),
        "minimum": min(daily_amounts),
        "maximum": max(daily_amounts),
        "valid_records": len(daily_amounts)
    }


# ==========================================
# SECTION 8: MONTHLY ADMISSION TRENDS
# ==========================================

def get_monthly_admissions(records):
    admissions = Counter()

    for record in records:
        admission_date = record["Date of Admission"]
        month = admission_date.strftime("%Y-%m")
        admissions[month] += 1

    return dict(sorted(admissions.items()))


# ==========================================
# SECTION 9: ORIGINAL DATA QUALITY WARNINGS
# ==========================================

def get_data_quality_warnings(records):
    warnings = {
        "negative_billing": 0,
        "invalid_stay": 0,
        "zero_day_stay": 0
    }

    for record in records:
        if record["Billing Amount"] < 0:
            warnings["negative_billing"] += 1

        days = calculate_length_of_stay(record)

        if days is None:
            warnings["invalid_stay"] += 1

        elif days == 0:
            warnings["zero_day_stay"] += 1

    return warnings


# ==========================================
# SECTION 10: ADVANCED DATA QUALITY ANALYSIS
# ==========================================

def inspect_data_quality(records):
    """
    Detect negative billing, invalid stays,
    zero-day stays and statistical billing outliers.

    The IQR method uses the 25th and 75th
    percentiles of non-negative billing values.

    Outliers are review flags, not confirmed errors.

    Returns:
        counts, findings, lower_limit, upper_limit
    """

    valid_bills = sorted(
        record["Billing Amount"]
        for record in records
        if record["Billing Amount"] >= 0
    )

    def percentile(values, fraction):
        if not values:
            return None

        position = (len(values) - 1) * fraction

        lower = int(position)
        upper = min(lower + 1, len(values) - 1)

        return (
            values[lower]
            + (values[upper] - values[lower])
            * (position - lower)
        )

    q1 = percentile(valid_bills, 0.25)
    q3 = percentile(valid_bills, 0.75)

    lower_limit = None
    upper_limit = None

    if q1 is not None:
        iqr = q3 - q1

        lower_limit = q1 - 1.5 * iqr
        upper_limit = q3 + 1.5 * iqr

    counts = {
        "Negative billing": 0,
        "Invalid stay": 0,
        "Zero-day stay": 0,
        "Billing outlier": 0
    }

    findings = []

    for index, record in enumerate(records, start=1):
        issues = []

        bill = record["Billing Amount"]

        if bill < 0:
            issues.append("Negative billing")

        elif (
            lower_limit is not None
            and (
                bill < lower_limit
                or bill > upper_limit
            )
        ):
            issues.append("Billing outlier")

        days = (
            record["Discharge Date"]
            - record["Date of Admission"]
        ).days

        if days < 0:
            issues.append("Invalid stay")

        elif days == 0:
            issues.append("Zero-day stay")

        for issue in issues:
            counts[issue] += 1
            findings.append((index, record, issue))

    return (
        counts,
        findings,
        lower_limit,
        upper_limit
    )


# ==========================================
# SECTION 11: DISPLAY CORE ANALYSIS
# ==========================================

def display_analysis(records):
    print("\n====================================")
    print("       HEALTHCARE DATA ANALYSIS")
    print("====================================")

    print("\nTOTAL PATIENT RECORDS")
    print(get_record_count(records))

    print("\nAGE STATISTICS")
    age_stats = get_age_statistics(records)

    if age_stats:
        print("Minimum age:", age_stats["minimum"])
        print("Maximum age:", age_stats["maximum"])
        print(f"Average age: {age_stats['average']:.2f}")
        print("Median age:", age_stats["median"])

    print("\nMEDICAL CONDITIONS")
    conditions = get_frequency(
        records, "Medical Condition"
    )

    for condition, count in conditions.items():
        print(f"{condition}: {count}")

    print("\nADMISSION TYPES")
    admission_types = get_frequency(
        records, "Admission Type"
    )

    for category, count in admission_types.items():
        print(f"{category}: {count}")

    print("\nTEST RESULTS")
    test_results = get_frequency(
        records, "Test Results"
    )

    for result, count in test_results.items():
        print(f"{result}: {count}")

    print("\nBILLING STATISTICS")
    billing = get_billing_statistics(records)

    if billing:
        print(f"Total billing: £{billing['total']:,.2f}")
        print(f"Average billing: £{billing['average']:,.2f}")
        print(f"Median billing: £{billing['median']:,.2f}")
        print(f"Minimum billing: £{billing['minimum']:,.2f}")
        print(f"Maximum billing: £{billing['maximum']:,.2f}")

    print("\nPATIENT SEARCH")
    search_term = "Bobby"

    matches = search_patients(records, search_term)

    print(f"Searching for: {search_term}")
    print(f"Matching records: {len(matches)}")

    if matches:
        for patient in matches:
            print(
                f"Name: {patient['Name']} | "
                f"Age: {patient['Age']} | "
                f"Condition: {patient['Medical Condition']}"
            )
    else:
        print("No matching patients found.")


# ==========================================
# SECTION 12: DISPLAY INTERMEDIATE ANALYSIS
# ==========================================

def display_intermediate_analysis(records):
    print("\n====================================")
    print("     INTERMEDIATE DATA ANALYSIS")
    print("====================================")

    print("\nLENGTH OF STAY STATISTICS")
    stay_stats = get_length_of_stay_statistics(records)

    if stay_stats:
        print("Minimum days:", stay_stats["minimum"])
        print("Maximum days:", stay_stats["maximum"])
        print(f"Average days: {stay_stats['average']:.2f}")
        print("Median days:", stay_stats["median"])
        print("Valid records:", stay_stats["valid_records"])

    print("\nLENGTH OF STAY BY MEDICAL CONDITION")
    condition_stays = compare_length_of_stay(
        records, "Medical Condition"
    )

    for condition, stats in condition_stays.items():
        print(
            f"{condition}: "
            f"{stats['average_days']:.2f} days "
            f"(records: {stats['count']})"
        )

    print("\nLENGTH OF STAY BY ADMISSION TYPE")
    admission_stays = compare_length_of_stay(
        records, "Admission Type"
    )

    for category, stats in admission_stays.items():
        print(
            f"{category}: "
            f"{stats['average_days']:.2f} days "
            f"(records: {stats['count']})"
        )

    print("\nBILLING BY MEDICAL CONDITION")
    condition_billing = compare_billing(
        records, "Medical Condition"
    )

    for condition, stats in condition_billing.items():
        print(
            f"{condition}: "
            f"Total £{stats['total']:,.2f}, "
            f"Average £{stats['average']:,.2f}"
        )

    print("\nBILLING BY ADMISSION TYPE")
    admission_billing = compare_billing(
        records, "Admission Type"
    )

    for category, stats in admission_billing.items():
        print(
            f"{category}: "
            f"Total £{stats['total']:,.2f}, "
            f"Average £{stats['average']:,.2f}"
        )

    print("\nBILLING PER DAY")
    daily_stats = get_billing_per_day_statistics(records)

    if daily_stats:
        print(f"Average: £{daily_stats['average']:,.2f}")
        print(f"Median: £{daily_stats['median']:,.2f}")
        print(f"Minimum: £{daily_stats['minimum']:,.2f}")
        print(f"Maximum: £{daily_stats['maximum']:,.2f}")
        print("Records included:", daily_stats["valid_records"])

    print("\nMONTHLY ADMISSIONS")
    monthly_admissions = get_monthly_admissions(records)

    for month, count in monthly_admissions.items():
        print(f"{month}: {count}")

    print("\nDATA QUALITY WARNINGS")
    warnings = get_data_quality_warnings(records)

    print("Negative billing:", warnings["negative_billing"])
    print("Invalid stays:", warnings["invalid_stay"])
    print("Zero-day stays:", warnings["zero_day_stay"])

    print("\n====================================")
    print("          ANALYSIS COMPLETED")
    print("====================================")


# ==========================================
# SECTION 13: MAIN PROGRAM
# ==========================================

if __name__ == "__main__":
    records = load_healthcare_data(
        "healthcare_dataset.csv"
    )

    if records:
        display_analysis(records)
        display_intermediate_analysis(records)
    else:
        print("No valid healthcare records available.")
