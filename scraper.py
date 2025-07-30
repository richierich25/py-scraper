import requests
import json

def get_user_input():
    year = input("Enter Year (e.g., 2025-2026): ")
    course = input("Enter Course (e.g., COMPUTER SCIENCE AND BUSINESS SYSTEMS): ")
    state = input("Enter State (e.g., Tamil Nadu): ")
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
    response = requests.get(base_url, params=params, headers=headers)
    try:
        data = response.json()
    except Exception as e:
        print("Failed to parse JSON response:", e)
        print("Raw response:", response.text)
        return None
    return data

def main():
    year, course, state = get_user_input()
    data = fetch_data(year, course, state)
    if data:
        print(json.dumps(data, indent=2, ensure_ascii=False))
    else:
        print("No data retrieved.")

if __name__ == "__main__":
    main()
