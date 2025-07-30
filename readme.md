# py-scraper

This Python script retrieves approved institute data from the AICTE dashboard for a given year, course, and state.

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

3. The script will print the JSON response from the AICTE dashboard.

## Notes
- The script uses a POST request to the AICTE data endpoint. If the endpoint or parameters change, update them in `scraper.py`.
- If you encounter issues with the response, check your internet connection or try again later.
