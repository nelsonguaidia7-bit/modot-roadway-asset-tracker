import csv
import random
from datetime import datetime, timedelta

def generate_roadway_data(filename="northeast_district_roads.csv", num_segments=45):
    """Simulates roadway asset inspection logs for MoDOT Northeast District corridors."""
    corridors = [
        ("US-61", "Hannibal Corridor"),
        ("I-72", "Mark Twain Memorial Bridge Approach"),
        ("US-36", "Monroe City - Hannibal Connector"),
        ("MO-79", "Mississippi River Scenic Route"),
        ("US-24", "Palmyra - Quincy Corridor")
    ]
    
    headers = [
        "segment_id", "route", "corridor_name", "mile_marker",
        "condition_score", "daily_traffic_aadt", "last_inspection", "priority_status"
    ]

    with open(filename, mode="w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(headers)

        for i in range(1, num_segments + 1):
            route, name = random.choice(corridors)
            segment_id = f"NE-{route}-{i:03d}"
            mile_marker = round(random.uniform(1.0, 48.5), 1)
            # Condition score: 100 = brand new, < 60 = poor condition
            condition_score = random.randint(42, 98)
            # Average Annual Daily Traffic (AADT)
            daily_traffic = random.randint(2500, 28000)
            days_ago = random.randint(15, 360)
            last_inspection = (datetime.now() - timedelta(days=days_ago)).strftime("%Y-%m-%d")
            
            # Preliminary risk tag
            if condition_score < 60 and daily_traffic > 12000:
                status = "CRITICAL"
            elif condition_score < 70:
                status = "MODERATE"
            else:
                status = "GOOD"

            writer.writerow([
                segment_id, route, name, mile_marker,
                condition_score, daily_traffic, last_inspection, status
            ])

def prioritize_maintenance(input_file="northeast_district_roads.csv", output_file="modot_maintenance_priority.csv"):
    """Calculates a weighted maintenance risk score and exports an engineering action report."""
    action_items = []
    total_segments = 0
    scores = []

    with open(input_file, mode="r") as file:
        reader = csv.DictReader(file)
        for row in reader:
            total_segments += 1
            cond = int(row["condition_score"])
            aadt = int(row["daily_traffic_aadt"])
            scores.append(cond)

            # Weighted Risk Index: combines structural wear (100 - condition) with traffic load
            wear_factor = 100 - cond
            traffic_weight = round(aadt / 1000, 2)
            risk_index = round(wear_factor * (1 + (traffic_weight * 0.05)), 2)

            if row["priority_status"] in ("CRITICAL", "MODERATE"):
                row["risk_index"] = risk_index
                action_items.append(row)

    # Sort descending by highest risk_index first
    action_items.sort(key=lambda x: x["risk_index"], reverse=True)

    fieldnames = [
        "segment_id", "route", "corridor_name", "mile_marker",
        "condition_score", "daily_traffic_aadt", "risk_index", "priority_status", "last_inspection"
    ]

    with open(output_file, mode="w", newline="") as out_file:
        writer = csv.DictWriter(out_file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(action_items)

    avg_condition = round(sum(scores) / total_segments, 2)
    critical_count = sum(1 for item in action_items if item["priority_status"] == "CRITICAL")

    print("--- MoDOT NORTHEAST DISTRICT ASSET SUMMARY ---")
    print(f"Total Highway Segments Evaluated: {total_segments}")
    print(f"Average Corridor Condition Score: {avg_condition} / 100")
    print(f"Critical Priority Segments:       {critical_count}")
    print(f"Total Action Items Exported:      {len(action_items)} -> {output_file}")

if __name__ == "__main__":
    generate_roadway_data()
    prioritize_maintenance()