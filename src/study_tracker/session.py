from datetime import datetime


class Session:
    def __init__(self, date, start_time, end_time, subject, activity):
        self.date = date
        self.start_time = start_time
        self.end_time = end_time
        self.subject = subject
        self.activity = activity

    def calculate_duration(self):
        start = datetime.strptime(self.start_time, "%I:%M %p")
        end = datetime.strptime(self.end_time, "%I:%M %p")

        duration = end - start
        return duration


if __name__ == "__main__":
    study = Session(
        "12/11/2026",
        "11:00 AM",
        "12:50 PM",
        "Python",
        "Work on final project"
    )

    print("Study duration:", study.calculate_duration())