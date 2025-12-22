import re

def clean_text(input_text):
    # Remove unnecessary line breaks and replace multiple spaces with a single space
    cleaned_text = re.sub(r'\s+', ' ', input_text)
    
    # Remove leading and trailing spaces
    cleaned_text = cleaned_text.strip()

    return cleaned_text

