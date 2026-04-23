from dotenv import load_dotenv
import os
from requests import get
import json
import csv


# Retrieve key from environment (personal key)
load_dotenv()
key = os.getenv("key")


def get_activities(activity: str, key: str):
    # searches for activities available in National Parks, returns activity name and ID
    url = f"https://developer.nps.gov/api/v1/activities?q={activity}&limit=1&api_key={key}"
    retrieve = get(url)
    result = json.loads(retrieve.content)["data"][0]
    return result

def get_parks(key: str, act_id: str = None):
    # searches for National Parks related to activity, returns activity name, ID, and parks containing activity
    if act_id != None:
        url = f"https://developer.nps.gov/api/v1/activities/parks?id={act_id}&api_key={key}"
    else:
        url = f"https://developer.nps.gov/api/v1/activities/parks?api_key={key}"
    retrieve = get(url)
    result = json.loads(retrieve.content)["data"][0]["parks"]
    return result

def get_amentities_by_places(parkCode: list, key: str):
    # searches for amentities within places within a list of park codes
    for i in parkCode:
        i = f"parkCode={i}"
    query = "&".join(parkCode)
    url = f"https://developer.nps.gov/api/v1/amenities/parksplaces?{query}&api_key={key}"
    retrieve = get(url)
    result = json.loads(retrieve.content)["data"]
    return result


# Question: What amentities are available in national parks with campgrounds?

# Get camping activity id
activity = "Camping"
acty_info = get_activities(activity, key)
camping_id = acty_info["id"]

# Find all parks with camping, save codes to search for amentities
camp_park_codes = list()
camp_parks = get_parks(key, camping_id)
for i in camp_parks:
    camp_park_codes.append(i["parkCode"])

# Return places with different amentities across all these parks, assign relevant data to list
NPcamp_amentities = list()
df = get_amentities_by_places(camp_park_codes, key)
for amentity in df:
    # Divide by amentity
    amentity_name = amentity[0]["name"]
    amentity_id = amentity[0]["id"]
    # Divide by park
    for park in amentity[0]["parks"]:
        park_code = park["parkCode"]
        park_name = park["fullName"]
        park_states = park["states"]
        # Add new row for each place, keeping park and amentity data
        for place in park["places"]:
            place_name = place["title"]
            place_id = place["id"]
            NPcamp_amentities.append({"Place_ID": place_id, "Place_Name": place_name,
                                      "Park_Code": park_code, "Park_Name": park_name, "States": park_states,
                                      "Amentity": amentity_name, "Amentity_ID": amentity_id})

# Assign data to csv, append new data if already created
# Determine if file exists and keys in dictionaries (homogenous)
file_exists = os.path.isfile("final_project/NPcamp_amentities.csv")
cols = list(NPcamp_amentities[0].keys())
# Open csv file in 'append' mode, add header if file did not exist
# otherwise, write rows (or new rows) to csv
with open("final_project/NPcamp_amentities.csv", "a") as df:
    writer = csv.DictWriter(df, fieldnames=cols)
    if not file_exists:
        writer.writeheader()
    writer.writerows(NPcamp_amentities)

# Analysis time!
# How many parks have restaurants/table service? What is the avg # of restaurants?

# Get list of all possible amentities
amentities = list()
for row in NPcamp_amentities:
    if row["Amentity"] not in amentities:
        amentities.append(row["Amentity"])

# For every amentity, find proportion of parks that possess at least 1 of that amentity
prop_ament = {}
for amentity in amentities:
    amen_list = list()
    park_list = list()
    for row in NPcamp_amentities:
        if row["Amentity"] == amentity:
            amen_list.append(row)
        if row["Park_Name"] not in park_list:
            park_list.append(row["Park_Name"])

    park_amen = list()
    for row in amen_list:
        if row["Park_Name"] not in park_amen:
            park_amen.append(row["Park_Name"])
    amen_prop = len(park_amen)/len(park_list)
    prop_ament[f"{amentity}"] = amen_prop
print(prop_ament)

# NEED MORE ANALYSIS

results = {}

# Save results to json file
with open("final_project/results.json", 'w') as jres:
    json.dump(results, jres)
print("Results of analysis saved to results.json")