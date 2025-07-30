import requests
import json

def get_user_input():
    """
    Prompt the user to enter Year, Course, and State.
    If the user provides blank input, default values are used.
    Returns:
        tuple: (year, course, state)
    """
    year = input("Enter Year (e.g., 2025-2026): ").strip()
    if not year:
        year = "2024-2025"
    course = input("Enter Course (e.g., COMPUTER SCIENCE AND BUSINESS SYSTEMS): ").strip()
    if not course:
        course = "COMPUTER SCIENCE AND BUSINESS SYSTEM"
    state = input("Enter State (e.g., Tamil Nadu): ").strip()
    if not state:
        state = "Kerala"
    return year, course, state

def fetch_data(year, course, state):
    """
    Fetch the list of approved institutes from the AICTE dashboard API
    based on the provided year, course, and state.
    Args:
        year (str): Academic year
        course (str): Course name
        state (str): State name
    Returns:
        list: JSON response from the API (list of institutes)
    """
    base_url = "https://facilities.aicte-india.org/dashboard/pages/php/approvedinstituteserver.php"
    params = {
        "method": "fetchdata",
        "year": year,
        "program": "Engineering and Technology",
        "level": "UG",
        "institutiontype": "1",
        "Women": "1",
        "Minority": "1",
        "state": state,
        "course": course
    }
    headers = {
        "User-Agent": "Mozilla/5.0 (compatible; py-scraper/1.0)"
    }
    # Print the full GET request URL for transparency/debugging
    full_url = requests.Request('GET', base_url, params=params).prepare().url
    print(f"GET Request: {full_url}\n")
    response = requests.get(base_url, params=params, headers=headers)
    try:
        data = response.json()
    except Exception as e:
        print("Failed to parse JSON response:", e)
        print("Raw response:", response.text)
        return None
    return data

def process_response(data, year, state, course):
    """
    Process the raw API response to extract only the required fields.
    Args:
        data (list): Raw JSON data from the API
        year (str): Academic year
        state (str): State name
        course (str): Course name
    Returns:
        list: List of dicts with selected institute details
    """
    processed = []
    for item in data:
        if not isinstance(item, list) or len(item) < 4:
            continue
        processed.append({
            "AICTEID": item[0],
            "Institute Name": item[1],
            "District": item[3],
            "Year": year,
            "State": state,
            "Course": course
        })
    return processed

def fetch_course_details(aicteid, course, year):
    """
    For a given AICTEID, fetch the list of approved courses for the specified year.
    Args:
        aicteid (str): Institute AICTE ID
        course (str): Course name
        year (str): Academic year
    Returns:
        list: JSON response from the API (list of courses for the institute)
    """
    base_url = "https://facilities.aicte-india.org/dashboard/pages/php/approvedcourse.php"
    params = {
        "method": "fetchdata",
        "aicteid": f"/{aicteid}/",
        "course": f"/{course}/",
        "year": f"/{year}"
    }
    headers = {
        "User-Agent": "Mozilla/5.0 (compatible; py-scraper/1.0)"
    }
    # Optionally print the GET request for debugging
    full_url = requests.Request('GET', base_url, params=params).prepare().url
    # print(f"GET Request: {full_url}")
    response = requests.get(base_url, params=params, headers=headers)
    try:
        data = response.json()
    except Exception as e:
        # Optionally print error for debugging
        return None
    return data

def main():
    """
    Main workflow:
    1. Get user input for year, course, and state.
    2. Fetch the list of institutes for the given parameters.
    3. Print the initial count of institutes found.
    4. For each institute, fetch its course details and filter only those
       that actually offer the requested course.
    5. Print the final count of filtered institutes.
    """
    year, course, state = get_user_input()
    data = fetch_data(year, course, state)
    if data:
        processed = process_response(data, year, state, course)
        from datetime import datetime
        timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        print(f'Initial Institutes Found at "{timestamp}" for YEAR: "{year}", COURSE: "{course}", STATE: "{state}" is {len(processed)}.\n')

        # Filter by course existence in course details API and extract Intake/Enrollment
        filtered = []
        for obj in processed:
            aicteid = obj["AICTEID"]
            course_details = fetch_course_details(aicteid, course, year)
            if not course_details or not isinstance(course_details, list):
                continue
            # Find the first entry where the course name contains the requested course (case-insensitive)
            matched_entry = None
            for entry in course_details:
                if isinstance(entry, list) and len(entry) >= 12:
                    if course.strip().lower() in entry[6].strip().lower():
                        matched_entry = entry
                        break
            if matched_entry:
                # Add Intake and Enrollment to the object
                obj_with_intake = obj.copy()
                try:
                    obj_with_intake["Intake"] = int(matched_entry[10]) if matched_entry[10] else 0
                except Exception:
                    obj_with_intake["Intake"] = 0
                try:
                    obj_with_intake["Enrollment"] = int(matched_entry[11]) if matched_entry[11] else 0
                except Exception:
                    obj_with_intake["Enrollment"] = 0
                filtered.append(obj_with_intake)

        timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        print(f'Total Institutes Found at "{timestamp}" for YEAR: "{year}", COURSE: "{course}", STATE: "{state}" is {len(filtered)}.')
        # Optionally print the filtered results as JSON
        print(json.dumps(filtered, indent=2, ensure_ascii=False))

        # Write filtered results to Result.csv
        import csv
        if filtered:
            keys = list(filtered[0].keys())
            with open("Result.csv", "w", newline='', encoding="utf-8") as csvfile:
                writer = csv.DictWriter(csvfile, fieldnames=keys)
                writer.writeheader()
                writer.writerows(filtered)
            print(f"\nCSV file 'Result.csv' has been created with {len(filtered)} records.")
        else:
            print("\nNo data to write to CSV.")
    else:
        print("No data retrieved.")

if __name__ == "__main__":
    main()
