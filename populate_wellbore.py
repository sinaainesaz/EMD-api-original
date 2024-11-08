import requests
import re
import json
from datetime import datetime

def fetch_wellbore_data(url):
    response = requests.get(url)
    response.raise_for_status()  # Raise an error for bad status codes
    return response.json()

def normalize_wellbore_name(name):
    name = name.upper().strip()
    name = re.sub(r'\s+', ' ', name)
    name = re.sub(r'[\-_/]', ' ', name)
    return name

def process_wellbore_data(entry):
    return {
        "wellbore_id_national": entry['wlbNpdidWellbore'],
        "wellbore_id_global": entry.get('wlbGlobalId', 'default_global_id'),  # Add a default or derive appropriately
        "wellbore_id_tenant": entry.get('wlbTenantId', 'default_tenant_id'),  # Add a default or derive appropriately
        "name": normalize_wellbore_name(entry['wlbWellboreName']),
        "field_name": entry.get('wlbField', 'Unknown Field'),
        "main_area": entry.get('wlbMainArea', 'Unknown Area'),
        "created_at": datetime.strptime(entry['wlbEntryDate'], "%d.%m.%Y").isoformat() if entry['wlbEntryDate'] else datetime.utcnow().isoformat(),
        "updated_at": datetime.strptime(entry['datesyncNPD'], "%d.%m.%Y").isoformat() if entry['datesyncNPD'] else datetime.utcnow().isoformat(),
        "total_depth": entry.get('wlbTotalDepth', 0.0),  # Add a default or handle appropriately
        "is_obsolete": False,
        "formation_name_at_total_depth": entry.get('wlbFormationAtTotalDepth', 'Unknown Formation'),
        "wellbore_description": entry.get('wlbDescription', 'No description available'),
        "first_exploitationDate": datetime.strptime(entry.get('wlbFirstExploitationDate', '01.01.1900'), "%d.%m.%Y").isoformat(),
        "last_exploitationDate": datetime.strptime(entry.get('wlbLastExploitationDate', '01.01.1900'), "%d.%m.%Y").isoformat(),
        "location_id_uuid": None  # Handle location separately if needed
    }

def populate_wellbores(url, api_url):
    data = fetch_wellbore_data(url)
    for entry in data['entries']:
        wellbore_data = process_wellbore_data(entry)
        response = requests.post(f"{api_url}/wellbores", json=wellbore_data)
        if response.status_code != 201:
            print(f"Failed to add wellbore: {wellbore_data['name']}")
            print(f"Response: {response.content.decode('utf-8')}")
        else:
            print(f"Successfully added wellbore: {wellbore_data['name']}")

# Example usage
populate_wellbores('https://hotell.difi.no/api/json/npd/wellbore/with-coordinates', 'http://localhost:5000/energymetadata-api')
