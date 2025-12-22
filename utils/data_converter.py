import csv
import json

def csv_to_json(file_path, output_file):
    # Initialize an empty list to hold the JSON objects
    json_list = []
    
    # Open the CSV file for reading
    with open(file_path, mode='r', encoding='utf-8') as csv_file:
        # Use csv.DictReader to read the CSV data
        reader = csv.DictReader(csv_file)
        
        for row in reader:
            # Create a dictionary for each row with the specified keys
            json_object = {
                "email": row["email"],
                "first_name": row["contact_name"],
                "position": row["title"],
                # "company_name": row["account_name"]
            }
            # Add the dictionary to the list
            json_list.append(json_object)

    # Save the JSON output to a file
    with open(output_file, mode='w', encoding='utf-8') as json_file:
        json.dump(json_list, json_file, indent=4)
        
        
def sta(inp):
    # Given string to be processed
    input_string_3 = inp

    # Splitting the string by '|'
    output_array_3 = input_string_3.split('|')

    # Replacing double curly brackets with single brackets in each string
    output_array_3_single_brackets = [s.replace('{{', '{').replace('}}', '}') for s in output_array_3]
    print(output_array_3_single_brackets)


# Example usage
# input_file_path = 'LeadLabs Runs - Data.csv'  # Replace with your CSV file path
# output_file_path = 'new-leads.json'    # Specify the output JSON file path
# csv_to_json(input_file_path, output_file_path)

# print(f"JSON data saved to {output_file_path}")

sta("Let me know if this is something you'd be interested in.|Would you be interested in hearing more about this?|Would you be interested in hearing more about this {{first_name}}?|Is this something you would be interested in hearing more about?|Open to a quick call?|How does me sending a little more information sound?|Can I send you more info?|Open to hearing more?|Would you be open to hearing more about it?|Sounds interesting? If yes, let's chat.|Is this something you'd be interested in?|Interested in hearing more? If yes, let's chat.|Worth a chat?")

