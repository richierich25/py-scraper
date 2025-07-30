# py-scraper

This Python script retrieves approved institute data from the AICTE dashboard for a given year, course, and state, and saves the filtered results to a CSV file.

## Prerequisites
- Python 3.7 or higher

## Installation
1. Clone or download this repository.
2. (Recommended) Create and activate a Python virtual environment:

On macOS/Linux:
```
python3 -m venv venv
source venv/bin/activate
```

On Windows:
```
python -m venv venv
venv\Scripts\activate
```

3. Install the required Python packages using the provided `requirements.txt` file:
```
pip install -r requirements.txt
```

## Usage
1. Run the script:

```
python scraper.py
```

2. When prompted, enter:
   - **Year** (e.g., `2025-2026`)
   - **Course** (e.g., `COMPUTER SCIENCE AND BUSINESS SYSTEMS`)
   - **State** (e.g., `Tamil Nadu`)

3. The script will:
   - Print the number of institutes found before and after filtering.
   - Print debug information about each GET request and course comparison.
   - Save the final filtered results to a file named `Result.csv` in the project directory.

## Output
- The output CSV file (`Result.csv`) will contain the following columns for each matching institute:
  - AICTEID
  - Institute Name
  - District
  - Year
  - State
  - Course
  - Intake
  - Enrollment

## Notes
- The script uses GET requests to the AICTE data endpoints. If the endpoint or parameters change, update them in `scraper.py`.
- If you encounter issues with the response, check your internet connection or try again later.
- The `Result.csv` file is ignored by git (see `.gitignore`) and will not be committed to the repository.
