import csv
import os
from datetime import datetime

def save_log(domain, user_input, ai_response):

    filename = f"data/{domain.lower()}.csv"

    os.makedirs("data", exist_ok=True)

    file_exists = os.path.exists(filename)

    with open(filename, "a", newline="", encoding="utf-8") as f:

        writer = csv.writer(f)

        if not file_exists:
            writer.writerow([
                "Timestamp",
                "Domain",
                "User_Input",
                "AI_Response"
            ])

        writer.writerow([
            datetime.now(),
            domain,
            user_input,
            ai_response
        ])