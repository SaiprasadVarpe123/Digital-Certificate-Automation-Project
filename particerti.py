import pandas as pd
from PIL import Image, ImageDraw, ImageFont
import smtplib
import io
from email.message import EmailMessage
import sys

# Ensure UTF-8 encoding for console output
sys.stdout.reconfigure(encoding='utf-8')

# Email Configuration
SMTP_SERVER = "smtp.gmail.com"  # Change if using a different email provider
SMTP_PORT = 587
SENDER_EMAIL = "tic.techassist@gmail.com"  # Replace with your email
SENDER_PASSWORD = "**** **** **** ****"   # Replace with your app password
# Certificate template settings
CERT_TEMPLATE = r"C:\Users\HP\OneDrive\Desktop\participation.png"  # Path to your certificate image
FONT_PATH = "arial.ttf"  # Adjust based on your system
NAME_FONT_SIZE = 60
EVENT_FONT_SIZE = 22  # Smaller font size for event name

# Text positions
NAME_POSITION = (650, 430)  
EVENT_POSITION = (870, 538)

# Function to generate certificate
def generate_certificate(participant_name, event_name):
    # Load certificate template
    cert_template = Image.open(CERT_TEMPLATE)
    draw = ImageDraw.Draw(cert_template)
    
    # Load fonts
    name_font = ImageFont.truetype(FONT_PATH, NAME_FONT_SIZE)
    event_font = ImageFont.truetype(FONT_PATH, EVENT_FONT_SIZE)

    # Add participant name
    draw.text(NAME_POSITION, participant_name, fill="black", font=name_font, anchor="mm")

    # Add event name (smaller font)
    draw.text(EVENT_POSITION, event_name, fill="black", font=event_font, anchor="mm")

    # Save certificate to memory
    cert_buffer = io.BytesIO()
    cert_template.save(cert_buffer, format="PNG")
    cert_buffer.seek(0)
    return cert_buffer

# Function to send email
def send_email(recipient_email, cert_buffer, participant_name, event_name):
    try:
        msg = EmailMessage()
        msg["Subject"] = f"Certificate for {event_name}"
        msg["From"] = SENDER_EMAIL
        msg["To"] = recipient_email
        msg.set_content(f"Dear {participant_name},\n\nCongratulations on participating in {event_name} event!\nYour dedication and effort are truly valued.\nStay connected for more exciting events!\nPlease find your certificate attached.\n\nBest regards,\nTIC Club")

        # Attach certificate
        msg.add_attachment(cert_buffer.getvalue(), maintype="image", subtype="png", filename=f"{participant_name}_Certificate.png")

        # Send email
        with smtplib.SMTP(SMTP_SERVER, SMTP_PORT) as server:
            server.starttls()
            server.login(SENDER_EMAIL, SENDER_PASSWORD)
            server.send_message(msg)

        print(f"✅ Certificate sent to {participant_name} ({recipient_email})")
    
    except Exception as e:
        print(f"❌ Failed to send certificate to {participant_name} ({recipient_email}): {e}")

# Process registrations
def process_registrations(csv_file):
    try:
        df = pd.read_csv(csv_file)

        for _, row in df.iterrows():
            name = row["Name"]
            email = row["Email"]
            event = row["Event"]

            # Generate certificate
            cert_buffer = generate_certificate(name, event)

            # Send email
            send_email(email, cert_buffer, name, event)

    except Exception as e:
        print(f"❌ Error processing registrations: {e}")

# Main Execution
if __name__ == "__main__":
    CSV_FILE = r"C:\Users\HP\OneDrive\Desktop\tech_fusion_registeration.csv"  # Replace with your actual CSV file path
    process_registrations(CSV_FILE)
