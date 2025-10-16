import concurrent.futures
import time
import random
import pandas as pd
from tqdm import tqdm
from datetime import datetime
import requests
from dhis2py import client

base_url = "https://dhis2.health.gov.mw/api"
username = "" 
password = ""


dhis2_client = client.DHIS2Client(base_url, username, password)

dataset_ids = [
    "mkD9UHGim8B", "B0UtGNECmZW", "B0UtGNECmZW", 
    "TZwgYAeQXxL", "q1Es3k3sZem", "hWDsGIjs16g",
    "aYZsjFwm4P9", "clFAnObeT24", "GzO4xPVk8pl", "zhGkS89Ju5r",
    "h4POFOPbISK", "fOiOJU7Vt2n", "JyCRZ1d9TLr", "ensHdPmqS5l", "JPOW1m0J9F2",
    "SibrDizn3Ha", "mLAtASimykI"
]

org_units = [
    "pciHYsH4glX",
    "gA0WGnhCnYt", "GjNQ12Y2l0F", "cfzBcWqPOoy",
    "JKAFWLrwdji", "zq5yo5iRvsL", "NW5K84KJ4xp", "HxziIaDjatq",
    "I4Vox6oteWl", "Rmh4wKR794k", "jBJ1nrUXKIu", "y3FF95NnZzl",
    "NFqFeBSH2Re", "EiLdri7MySb"
]

org_unit_names = {}
for ou in tqdm(org_units, desc="Fetching Org Units", unit="org"):
    try:
        ou_meta = dhis2_client.fetch_orgunit_metadata(ou)
        org_unit_names[ou] = ou_meta.get("name", ou)
    except Exception as e:
        org_unit_names[ou] = f"Error fetching name ({e})"
    time.sleep(random.uniform(0.5, 1.5))

dataset_metadata = {}
for dataset_id in tqdm(dataset_ids, desc="Fetching Dataset Metadata", unit="dataset"):
    try:
        metadata = dhis2_client.fetch_dataset_metadata(dataset_id)
        dataset_metadata[dataset_id] = {
            "name": metadata.get("name", dataset_id),
            "timely_days": int(metadata.get("timelyDays", 0))
        }
    except Exception as e:
        dataset_metadata[dataset_id] = {
            "name": f"Error fetching dataset ({e})",
            "timely_days": 0
        }

def fetch_single_report(dataset_id, period, org_unit_id):
    dataset_name = dataset_metadata[dataset_id]["name"]
    timely_days = dataset_metadata[dataset_id]["timely_days"]
    org_unit_name = org_unit_names.get(org_unit_id, org_unit_id)

    status = "Not Entered"
    complete_date_fmt = "" 

    try:
        dataset = dhis2_client.fetch_dataset(dataset_id, period, org_unit_id)
        complete_date_str = dataset.get("completeDate")

        if complete_date_str:
            complete_date = datetime.strptime(
                complete_date_str, "%Y-%m-%dT%H:%M:%S.%f%z"
            )
            complete_date_fmt = complete_date.strftime("%Y-%m-%d")
            first_day_of_month = datetime(
                complete_date.year, complete_date.month, 1,
                tzinfo=complete_date.tzinfo
            )
            delay = (complete_date - first_day_of_month).days
            status = "Late" if delay > timely_days else "On Time"

    except requests.exceptions.HTTPError as e:
        status = f"HTTPError {e.response.status_code}"
        complete_date_fmt = "" 

    except Exception as e:
        status = f"Error: {str(e)[:50]}"
        complete_date_fmt = ""

    return {
        "Org Unit": org_unit_name,
        "Report Name": dataset_name,
        "Period": period,
        "Complete Date": complete_date_fmt,
        "Status": status
    }

periods = [f"2025{month:02d}" for month in range(8, 10)]  # August - September 2025

tasks = []
for dataset_id in dataset_ids:
    for period in periods:
        for org_unit_id in org_units:
            tasks.append((dataset_id, period, org_unit_id))

rows = []

max_workers = 20
with concurrent.futures.ThreadPoolExecutor(max_workers=max_workers) as executor:
    futures = [executor.submit(fetch_single_report, *t) for t in tasks]
    for f in tqdm(concurrent.futures.as_completed(futures), total=len(tasks), desc="Fetching Reports", unit="req"):
        rows.append(f.result())
        time.sleep(0.05)


df = pd.DataFrame(rows)
output_file = "dhis2_reporting_status.xlsx"
df.to_excel(output_file, index=False)

print(f"\nData exported successfully to {output_file}")
