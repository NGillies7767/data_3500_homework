from dotenv import load_dotenv  # loads .env with key for API access
import os                       # reads location of files within environment
from requests import get        # retrieves data from API
import json                     # translation between dictionaries/lists and .json files
import csv                      # translation between dictionaries/lists and .csv files
import numpy as np              # easy statistical calculations (summary statistics)

## ----------------------------------- Initialization -----------------------------------
## We want to identify the libraries, keys, and functions needed to handle the National
## Park API data. Additionally, this will also store some functions either to remove
## clutter or to seperate different actions. (As I write this, mostly to remove clutter
## from bottom of the screen)

## Questions: Using the National Park API data...
## What is the distribution of amentities across national parks with campgrounds?
## How does the distribution of amentities differ across parks vs. places?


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


def get_dist(amentity: str, data: list, full_park_list: list, full_place_list: list):
    parks = amentity_dist_of_parks(amentity, data, full_park_list)
    places = amentity_dist_of_places(amentity, data, full_place_list)
    return parks, places


def amentity_dist_of_parks(amentity, data, all_parks):
    # Finds the proportion of parks with an amentity and summary statistics for distribution of places with amentites per park with at least one of amentity
    
    # Get a list of parks with the amentity, count the number of places with that amentity in each park
    park_list = list()
    place_count_dict = {}
    for park in all_parks:
        place_count_dict[park] = 0
    for row in data:
        if row["Amentity"] == amentity:
            place_count_dict[row["Park_Name"]] += 1
            if row["Park_Name"] not in park_list:
                park_list.append(row["Park_Name"])
    
    # Find summary statistics
    place_count = list(place_count_dict.values())
    temp = list()
    for i in place_count:
        if i >= 1:
            temp.append(i)
    place_count = temp
    park_prop = len(park_list)/len(all_parks)
    minc, q_one, median, q_thr, maxc = np.quantile(place_count, [0, 0.25, 0.5, 0.75, 1])
    mean = np.mean(place_count)
    results = {"%Park": park_prop, "n": len(park_list), "Min": minc, "Q1": q_one, "Median": median, "Mean": mean, "Q3": q_thr, "Max": maxc}
    return results


def amentity_dist_of_places(amentity, data, all_places):
    # Finds the proportion of places with an amentity and summary statistics for distribution of amentites per place with at least one of amentity

    # Get a list of places with the amentity, count the amentities in each place
    place_list = list()
    ament_count_dict = {}
    for park in all_places:
        ament_count_dict[park] = 0
    for row in data:
        if row["Amentity"] == amentity:
            ament_count_dict[row["Place_Name"]] += 1
            if row["Place_Name"] not in place_list:
                place_list.append(row["Place_Name"])
    
    # Find summary statistics
    ament_count = list(ament_count_dict.values())
    temp = list()
    for i in ament_count:
        if i >= 1:
            temp.append(i)
    ament_count = temp
    place_prop = len(place_list)/len(all_places)
    minc, q_one, median, q_thr, maxc = np.quantile(ament_count, [0, 0.25, 0.5, 0.75, 1])
    mean = np.mean(ament_count)
    results =  {"%Places": place_prop, "n": len(place_list), "Min": minc, "Q1": q_one, "Median": median, "Mean": mean, "Q3": q_thr, "Max": maxc}
    return results



## ----------------------------------- Data Gathering/Cleaning -----------------------------------
## Pull data from National Park API, we want to gather data about each park and left join to the
## places in each park. For each place, we will left join for each different amentity for each place.
## This means duplicated park and place names within the data, but this will be the easiest way to
## organize the data in this context.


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


## ----------------------------------- Analysis -----------------------------------
## Reiterate and answer our questions with our output:
## What is the distribution of amentities across all parks with campgrounds?
## How does the distribution of amentities differ across parks vs. places?


# Initialize storage of results
results = []

# Get list of all possible amentities
amentities = list()
for row in NPcamp_amentities:
    if row["Amentity"] not in amentities:
        amentities.append(row["Amentity"])

# Get list of all parks
full_park_list = list()
for row in NPcamp_amentities:
    if row["Park_Name"] not in full_park_list:
        full_park_list.append(row["Park_Name"])

# Get list of all places
full_place_list = list()
for row in NPcamp_amentities:
    if row["Place_Name"] not in full_place_list:
        full_place_list.append(row["Place_Name"])

# Print summary values for entire dataset:
print("National Park Camping Dataset Overview:")
print("----------------------------------------------")
print(f"# of rows (n): {len(NPcamp_amentities)}")
print(f"# of Amentities: {len(amentities)}")
print(f"# of Parks: {len(full_park_list)}")
print(f"# of Places: {len(full_place_list)}")
print("----------------------------------------------")
print("\n")

# For every amentity, find:
# proportion of parks that possess at least 1 of that amentity, proportion of all places with amentities
# minimum, Q1, mean, Q3, max of count of amentities per park, same for all places with amentities
print("Distributions for Amentities:")
for amentity in amentities:
    print("----------------------------------------------")
    print(f"Amentity: {amentity}\n")
    prop_ament = {"Amentity": amentity}
    ament_dists = get_dist(amentity, NPcamp_amentities, full_park_list, full_place_list)

    park_props = ament_dists[0]
    print(f"\t% of Parks with at least 1: {park_props["%Park"]:.02f}")
    print(f"\t# of Parks with at least 1 (n): {park_props["n"]}")
    print(f"\tPark Count Summary Stats:\n\tMin: {park_props["Min"]}, Q1: {park_props["Q1"]}, Median: {park_props["Median"]}, Mean: {park_props["Mean"]:.02f}, Q3: {park_props["Q3"]}, Max: {park_props["Max"]}")
    prop_ament["Per Park"] = park_props
    print()

    place_props = ament_dists[1]
    print(f"\t% of Places with at least 1: {place_props["%Places"]:.02f}")
    print(f"\t# of Places with at least 1 (n): {place_props["n"]}")
    print(f"\tPlace Count Summary Stats:\n\tMin: {place_props["Min"]}, Q1: {place_props["Q1"]}, Median: {place_props["Median"]}, Mean: {place_props["Mean"]:.02f}, Q3: {place_props["Q3"]}, Max: {place_props["Max"]}")
    prop_ament["Per Place"] = place_props
    results.append(prop_ament)
    print()
print("----------------------------------------------")

# Save results to results.json file (overwrite for every time this script runs)
with open("final_project/results.json", 'w') as jres:
    json.dump(results, jres)
print("Results of analysis saved to results.json")