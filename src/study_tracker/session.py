
from datetime import datetime, timedelta, date, time


class Session:
    """Represent an individual study session."""

    def __init__(self, date, start_time, end_time, subject, activity):
        self.date = date
        self.start_time = start_time
        self.end_time = end_time
        self.subject = subject
        self.activity = activity

    def __repr__(self):
        return (
            f"Session(date={self.date}, "
            f"subject='{self.subject}', "
            f"activity='{self.activity}')"
    )    

    def calculate_duration(self):
        """Calculate the duration of a study session."""

        # Convert date
        if isinstance(self.date, str):
            session_date = datetime.strptime(
                self.date, "%m/%d/%Y"
            ).date()
        else:
            session_date = self.date

        # Convert start time
        if isinstance(self.start_time, str):
            start = datetime.strptime(
                self.start_time, "%I:%M %p"
            ).time()
        else:
            start = self.start_time

        # Convert end time
        if isinstance(self.end_time, str):
            end = datetime.strptime(
                self.end_time, "%I:%M %p"
            ).time()
        else:
            end = self.end_time

        # Combine date and time
        start_datetime = datetime.combine(session_date, start)
        end_datetime = datetime.combine(session_date, end)

        # Handle sessions crossing midnight
        if end_datetime < start_datetime:
            end_datetime += timedelta(days=1)

        return end_datetime - start_datetime


if __name__ == "__main__":

    study = Session(
        "12/11/2026",
        "11:00 AM",
        "12:50 PM",
        "Python",
        "Work on final project"
    )

    duration = study.calculate_duration()

    print("STUDY SESSION")
    print("-------------------------")
    print("Subject:", study.subject)
    print("Activity:", study.activity)
    print("Duration:", duration)
    print("Hours:", round(duration.total_seconds() / 3600, 2))
