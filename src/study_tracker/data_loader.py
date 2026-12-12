

import polars as pl


class StudyDataLoader:

    def __init__(self, file_path="data/study_sessions.xlsx"):
        self.file_path = file_path

    def load_data(self):
        """Load study session records from Excel."""
        data = pl.read_excel(self.file_path)
        return data

    def display_data(self):
        """Display the loaded study records."""
        data = self.load_data()

        print("Study Session Data")
        print(data)

        print(f"\nTotal study sessions: {data.height}")
        print(f"Total columns: {data.width}")

        return data


if __name__ == "__main__":
    loader = StudyDataLoader()
    loader.display_data()

