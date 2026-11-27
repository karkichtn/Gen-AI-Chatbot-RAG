
import re

def clean_text(text):

    # Remove extra spaces and newlines
    text = re.sub(r'\s+', ' ', text)

    # Remove unwanted special characters
    text = re.sub(r'[^\w\s.,!?;:()\'"-]', '', text)

    # Remove leading and trailing spaces
    text = text.strip()

    return text
