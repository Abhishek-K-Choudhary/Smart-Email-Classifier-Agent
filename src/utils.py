import re

def extract_vessel_name(text):
    # Matches common prefixes + All caps names (e.g., MV GLOBAL STAR)
    pattern = r'\b(MV|MT|SS|MS|M/V|M/T)\s+([A-Z]{2,}(?:\s+[A-Z]{2,})*)'
    match = re.search(pattern, text)
    if match:
        return f"{match.group(1)} {match.group(2)}"
    return "Unknown Vessel"