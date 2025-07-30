
import requests
import json

def get_user_input():
    year = input("Enter Year (e.g., 2025-2026): ").strip()
    if not year:
        year = "2025-2026"
    course = input("Enter Course (e.g., COMPUTER SCIENCE AND BUSINESS SYSTEMS): ").strip()
    if not course:
        course = "COMPUTER SCIENCE AND BUSINESS SYSTEMS"
    state = input("Enter State (e.g., Tamil Nadu): ").strip()
    if not state:
        state = "Kerala"
    return year, course, state

def fetch_data(year, course, state):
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
    year, course, state = get_user_input()
    data = fetch_data(year, course, state)
    if data:
        processed = process_response(data, year, state, course)
        from datetime import datetime
        timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        print(f'Initial Institutes Found at "{timestamp}" for YEAR: "{year}", COURSE: "{course}", STATE: "{state}" is {len(processed)}.\n')

        # Filter by course existence in course details API
        filtered = []
        for obj in processed:
            aicteid = obj["AICTEID"]
            course_details = fetch_course_details(aicteid, course, year)
            if not course_details or not isinstance(course_details, list):
                continue
            # Check if any entry in course_details has the course name matching (case-insensitive, strip spaces)
            found = False
            for entry in course_details:
                if isinstance(entry, list) and len(entry) >= 7:
                    print(f'Comparing AICTE ID {aicteid}: "{entry[6].strip().lower()}" == "{course.strip().lower()}"')
                    if entry[6].strip().lower() == course.strip().lower():
                        found = True
                        print()
                        break
            if found:
                filtered.append(obj)

        timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        print(f'Total Institutes Found at "{timestamp}" for YEAR: "{year}", COURSE: "{course}", STATE: "{state}" is {len(filtered)}.')
        # print(json.dumps(filtered, indent=2, ensure_ascii=False))
    else:
        print("No data retrieved.")

if __name__ == "__main__":
    main()
