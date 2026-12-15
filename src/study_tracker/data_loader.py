

from pathlib import Path
import polars as pl
from rich.console import Console
from rich.table import Table
from .session import Session


class StudyDataLoader:
    """Load, clean, and process study session data."""

    def __init__(self, file_path=None):
        project_root = Path(__file__).resolve().parents[2]

        if file_path is None:
            self.file_path = project_root / "data" / "study_sessions.xlsx"
        else:
            self.file_path = Path(file_path)

    def load_data(self):
        """Load Excel data and calculate study hours."""

        if not self.file_path.exists():
            raise FileNotFoundError(
                f"Excel file not found: {self.file_path}"
            )

        # Read the Excel workbook
        data = pl.read_excel(self.file_path)

        # Remove extra spaces from column names
        data = data.rename({
            column: column.strip()
            for column in data.columns
        })

        # Check required columns
        required_columns = [
            "Date",
            "Start_Time",
            "End_Time",
            "Subject",
            "Activity"
        ]

        missing = [
            column for column in required_columns
            if column not in data.columns
        ]

        if missing:
            raise ValueError(
                f"Missing required columns: {missing}"
            )

        # Clean subject names
                # Clean subject names
        data = data.with_columns(
            pl.col("Subject")
            .str.strip_chars()
            .str.to_titlecase()
            .alias("Subject")
        )
    
        data = data.filter(
            pl.col("Date").is_not_null()
            & pl.col("Start_Time").is_not_null()
            & pl.col("End_Time").is_not_null()
        )

        # Convert start and end times into seconds
        start_seconds = (
            pl.col("Start_Time").dt.hour().cast(pl.Int64) * 3600
            + pl.col("Start_Time").dt.minute().cast(pl.Int64) * 60
            + pl.col("Start_Time").dt.second().cast(pl.Int64)
        )

        end_seconds = (
            pl.col("End_Time").dt.hour().cast(pl.Int64) * 3600
            + pl.col("End_Time").dt.minute().cast(pl.Int64) * 60
            + pl.col("End_Time").dt.second().cast(pl.Int64)
        )

        # Calculate study duration
        # Account for sessions crossing midnight
        adjusted_end = (
            pl.when(end_seconds < start_seconds)
            .then(end_seconds + 86400)
            .otherwise(end_seconds)
        )

        data = data.with_columns(
            (
                (adjusted_end - start_seconds) / 3600
            ).round(2).alias("Hours")
        )

        # Sort records
        data = data.sort(["Date", "Start_Time"])

        # Display dates and times clearly
        data = data.with_columns(
            pl.col("Start_Time")
            .dt.strftime("%I:%M %p")
            .alias("Start_Time"),

            pl.col("End_Time")
            .dt.strftime("%I:%M %p")
            .alias("End_Time")
        )

        return data
    
    def create_sessions(self):
        """Create Session objects from the loaded data."""
        data = self.load_data()

        sessions = []

        for row in data.iter_rows(named=True):
            session = Session(
                date=row["Date"],
                start_time=row["Start_Time"],
                end_time=row["End_Time"],
                subject=row["Subject"],
                activity=row["Activity"]
            )

            sessions.append(session)

        return sessions


    def display_data(self):
        """Display study records and summary."""

        data = self.load_data()

        print("\n========== STUDY SESSION DATA ==========")
        print(data)

        
    def display_summary(self):
        data = self.load_data()
        
        print("\n========== STUDY SUMMARY ==========")

        print("Total study sessions:", data.height)

        total_hours = data.select(
            pl.col("Hours").sum()
        ).item()

        print("Total study hours:", round(total_hours, 2))

        print("\nStudy hours by subject:")

        summary = (
            data.group_by("Subject")
            .agg(
                pl.col("Hours").sum().round(2)
                .alias("Total_Hours")
            )
            .sort("Total_Hours", descending=True)
        )

        table = Table(title="Study Hours by Subject")
        table.add_column("Subject")
        table.add_column("Total Hours")

        for row in summary.iter_rows(named=True):
            table.add_row(row["Subject"], str(row["Total_Hours"]))

        Console().print(table)

        # Warn about unusually long sessions
        unusual = data.filter(pl.col("Hours") > 12)

        if unusual.height > 0:
            print("\nWARNING: Please verify unusually long sessions.")
            print(unusual)



   
    def most_studied_subject(self):
        data = self.load_data()

        result = (
                data.group_by("Subject")
                .agg(
                    pl.col("Hours").sum().alias("Total_Hours")
                )
                .sort("Total_Hours", descending=True)
            )

        top = result.row(0)

        print("\n===== MOST STUDIED SUBJECT =====")
        print("Subject:", top[0])
        print("Hours:", round(top[1], 2))

    def most_productive_day(self):
        data = self.load_data()

        result = (
            data.group_by("Date")
            .agg(
                pl.col("Hours").sum().alias("Total_Hours")
            )
            .sort("Total_Hours", descending=True)
        )

        top = result.row(0)

        print("\n===== MOST PRODUCTIVE DAY =====")
        print("Date:", top[0])
        print("Hours:", round(top[1], 2))

    def longest_session(self):
        sessions = self.create_sessions()

        longest = max(sessions, key=lambda s: s.calculate_duration())
        hours = round(longest.calculate_duration().total_seconds() / 3600, 2)

        print("\n===== LONGEST SESSION =====")
        print("Date:", longest.date)
        print("Subject:", longest.subject)
        print("Activity:", longest.activity)
        print("Hours:", hours)
        
if __name__ == "__main__":
    loader = StudyDataLoader()
    loader.display_data()

