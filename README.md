
My question
 My questionis: How much time do I actually spend studying, and which subjects take most of my study time? I chose this question because I am taking several college courses at the same time, including Operating Systems, Python, Economics, and Child Literature. I wanted to compare my study habits with my expectations and see where most of my time goes.

My Data
I collected my own study-session data over. i have 41 sesssions over this 2 weeks (dec 1 to dec15). Every time I studied, attended class, completed assignments, or worked on projects, I recorded the date, start time, end time, subject, and activity in an Excel spreadsheet. My dataset contains study sessions for Operating Systems, Python, Economics, and Child Literature. Some rows were incomplete and some study durations had to be calculated automatically from the recorded start and end times. The program cleans the data and calculates total study hours using Polars.while i was recording one row was empty and my code filters out rows with no date or time . 
"python" and "Python" were typed differently, and my code makes them the same and my notes notes column was emoty which caused warning.

My classes
My project uses two classes: Session and StudyDataLoader. The Session class represents one study session and stores the date, start time, end time, subject, and activity. It also contains a calculate_duration() method that calculates the length of a session and handles cases where a session crosses midnight.
The StudyDataLoader class is responsible for loading the Excel spreadsheet, validating required columns, cleaning the data, calculating study hours, generating summaries, and creating Session objects. It also performs analysis such as finding total study hours, showing study sessions, identifying the most studied subject, and finding the most productive study day. I separated these responsibilities because Session represents an individual record while StudyDataLoader manages collections of records and performs analysis.
 And now i have added new method which os longest_session() and to make session objects it calls create_sessions().in result dec 12 operating systems was 4.5hours.


One thing that went wrong
One problem I encountered was calculating study-session durations correctly. At first, I tried using the recorded start and end times directly, but I needed to handle sessions that might cross midnight. I also had to make sure incomplete rows did not cause errors during processing. After testing different approaches, I used Polars expressions to calculate durations and filter out incomplete records. Once I added the validation and cleaning steps, the program worked correctly and produced accurate study-hour calculations.
Another was hours looked wrong 10:00 to 11:53 showed 1.03 instead 1.88 because .dt.minute() returns Int8, which only holds numbers up to 127 so minutes*60 overflowed.
I fixed it by adding .cast(pl.Int64) to hour, minute and second and afterward, total hours went from 61.92 to 67.37

How to run it
1. Open the project folder.

2. Install dependencies:

uv sync

3. Run the program:

uv run main.py

Example:

Select option 2 to view the study summary.

The program loads the Excel file, calculates study hours, and displays study statistics.