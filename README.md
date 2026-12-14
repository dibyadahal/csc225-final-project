# Study Tracker

## Project Overview

Study Tracker is a Python application developed for the CSC-225 Advanced Python Programming course.

The purpose of this project is to organize, track, and analyze personal study sessions using data stored in an Excel spreadsheet.

## Project Objectives

- Record personal study sessions.
- Load study data from Excel.
- Calculate study session durations.
- Calculate total study hours.
- Summarize study hours by subject.
- Identify unusually long study sessions.

## Technologies Used

- Python
- Polars
- Rich
- Excel
- uv
- Git and GitHub

## Project Structure

```text
study-tracker/
├── data/
│   └── study_sessions.xlsx
├── src/
│   └── study_tracker/
│       ├── __init__.py
│       ├── data_loader.py
│       └── session.py
├── .python-version
├── pyproject.toml
├── README.md
└── uv.lock
```

## Installation

1. Clone the repository.
2. Open the project folder.
3. Install dependencies using uv.

```bash
uv sync
```

## Running the Project

Run the data loader:

```bash
uv run python src/study_tracker/data_loader.py
```

Run the session module:

```bash
uv run python src/study_tracker/session.py
```

## Data Source

The application uses a personal Excel spreadsheet named `study_sessions.xlsx` containing study dates, start times, end times, subjects, activities, and notes.

## Project Status

The project is under development. Testing, documentation, and additional functionality are being completed as part of the final submission.

## Features

- Import study-session records from an Excel spreadsheet.
- Display recorded study sessions in a readable table.
- Calculate study duration in hours.
- Handle study sessions that cross midnight in the data loader.
- Calculate total study hours.
- Group and summarize study hours by subject.
- Identify unusually long study sessions for verification.

## Data Processing

The application uses Polars to process the Excel data.

The `StudyDataLoader` class is responsible for:
- Loading the Excel spreadsheet.
- Processing start and end times.
- Calculating study duration.
- Displaying study records.
- Generating study summaries.

The `Session` class demonstrates object-oriented programming by storing individual study-session information and calculating its duration.

## Study Data Format

The Excel spreadsheet contains the following columns:

| Column | Description |
|---|---|
| Date | Date of the study session |
| Start_Time | Session starting time |
| End_Time | Session ending time |
| Subject | Subject studied |
| Activity | Description of the activity |
| Hours | Calculated study hours |
| Notes | Additional information |

## Example Output

The application displays:

- Total number of study sessions.
- Total study hours.
- Study hours grouped by subject.
- Individual study-session records.
- Warnings for unusually long sessions.

## Development Environment

- Python 3.15
- uv package manager
- Polars
- Rich
- Git
- GitHub
- Visual Studio Code

## Future Improvements

- Add interactive charts for study statistics.
- Add more advanced filtering options.
- Develop a graphical user interface.
- Allow users to add new study sessions directly.

## Author

Developed as a CSC-225 Advanced Python Programming final project.


My question
 My questionis: How much time do I actually spend studying, and which subjects take most of my study time? I chose this question because I am taking several college courses at the same time, including Operating Systems, Python, Economics, and Child Literature. I wanted to compare my study habits with my expectations and see where most of my time goes.

My Data
I collected my own study-session data over multiple weeks. Every time I studied, attended class, completed assignments, or worked on projects, I recorded the date, start time, end time, subject, and activity in an Excel spreadsheet. My dataset contains study sessions for Operating Systems, Python, Economics, and Child Literature. Some rows were incomplete and some study durations had to be calculated automatically from the recorded start and end times. The program cleans the data and calculates total study hours using Polars.

My classes
My project uses two classes: Session and StudyDataLoader. The Session class represents one study session and stores the date, start time, end time, subject, and activity. It also contains a calculate_duration() method that calculates the length of a session and handles cases where a session crosses midnight.

The StudyDataLoader class is responsible for loading the Excel spreadsheet, validating required columns, cleaning the data, calculating study hours, generating summaries, and creating Session objects. It also performs analysis such as finding total study hours, showing study sessions, identifying the most studied subject, and finding the most productive study day. I separated these responsibilities because Session represents an individual record while StudyDataLoader manages collections of records and performs analysis.

One thing that went wrong
One problem I encountered was calculating study-session durations correctly. At first, I tried using the recorded start and end times directly, but I needed to handle sessions that might cross midnight. I also had to make sure incomplete rows did not cause errors during processing. After testing different approaches, I used Polars expressions to calculate durations and filter out incomplete records. Once I added the validation and cleaning steps, the program worked correctly and produced accurate study-hour calculations.

How to run it
1. Open the project folder.

2. Install dependencies:

uv sync

3. Run the program:

uv run main.py

Example:

Select option 2 to view the study summary.

The program loads the Excel file, calculates study hours, and displays study statistics.