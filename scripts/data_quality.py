import pandas as pd
import logging

# 🔹 Alert function
import smtplib
from email.mime.text import MIMEText

def send_alert(message):
    sender_email = "adarshinfinity8285@gmail.com"
    receiver_email = "adarshinfinity8285@gmail.com"
    app_password = "oiaq ixft kgsf lfvn"

    msg = MIMEText(message)
    msg["Subject"] = "🚨 Data Pipeline Alert"
    msg["From"] = sender_email
    msg["To"] = receiver_email

    try:
        server = smtplib.SMTP("smtp.gmail.com", 587)
        server.starttls()
        server.login(sender_email, app_password)
        server.send_message(msg)
        server.quit()
        print("📧 Email alert sent!")
    except Exception as e:
        print("❌ Error:", e)

# 🔹 Configure logging
logging.basicConfig(
    filename="logs/pipeline.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

# 🔹 Load data
def load_data():
    df = pd.read_csv("data/sales_data.csv")
    logging.info("Data loaded successfully")
    return df

# 🔹 Check NULL values
def check_nulls(df):
    logging.info("Checking NULL values")
    null_counts = df.isnull().sum()

    for column, count in null_counts.items():
        if count > 0:
            logging.error(f"{column} has {count} NULL values")
            send_alert(f"{column} has {count} NULL values")

# 🔹 Check duplicates
def check_duplicates(df):
    logging.info("Checking duplicates")
    duplicates = df.duplicated().sum()

    if duplicates > 0:
        logging.error(f"Found {duplicates} duplicate rows")
        send_alert(f"Found {duplicates} duplicate rows")

# 🔹 Check schema
def check_schema(df):
    logging.info("Checking schema")

    expected_columns = ["order_id", "customer_id", "amount", "order_date"]

    for col in expected_columns:
        if col not in df.columns:
            logging.error(f"Missing column: {col}")
            send_alert(f"Missing column: {col}")

# 🔹 Run all checks
def run_checks():
    logging.info("🚀 Pipeline started")

    df = load_data()
    check_nulls(df)
    check_duplicates(df)
    check_schema(df)

    logging.info("✅ Pipeline completed")

# 🔹 Entry point
if __name__ == "__main__":
    run_checks()