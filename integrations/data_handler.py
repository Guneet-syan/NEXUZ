import os
import pandas as pd
from google.oauth2.service_account import Credentials
from googleapiclient.discovery import build
from dotenv import load_dotenv

load_dotenv()

class NexuzDataSync:
    def __init__(self):
        self.scopes = ['https://www.googleapis.com/auth/spreadsheets']
        self.sheet_id = os.getenv("GOOGLE_SHEETS_ID")
        self.service_account_file = os.getenv("GOOGLE_SERVICE_ACCOUNT_FILE")
        
        if self.service_account_file and os.path.exists(self.service_account_file):
            self.creds = Credentials.from_service_account_file(
                self.service_account_file, scopes=self.scopes
            )
            self.service = build('sheets', 'v4', credentials=self.creds)
        else:
            self.service = None

    def append_call_log(self, name, number, picked, duration, outcome):
        """Appends a new call log entry to the Google Sheet."""
        if not self.service:
            print(f"Sheet Sync Simulation: {name} | {number} | Picked: {picked} | {outcome}")
            return False

        values = [[name, number, "YES" if picked else "NO", duration, outcome]]
        body = {'values': values}
        
        result = self.service.spreadsheets().values().append(
            spreadsheetId=self.sheet_id, 
            range="CallLogs!A:E",
            valueInputOption="USER_ENTERED", 
            body=body
        ).execute()
        
        return result

    def update_school_status(self, school_name, status, payment):
        """Updates the enrollment status of a school."""
        # Logic to find row and update columns
        pass

if __name__ == "__main__":
    # Example usage
    # sync = NexuzDataSync()
    # sync.append_call_log("Principal Miller", "+15551234", True, "2:30", "Interested")
    print("Data Sync Integrator Ready.")
