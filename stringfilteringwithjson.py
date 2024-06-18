import json

input_str = '{"a":"b","e":{"f":"g"},"c":"d"}'

# Parse the input string into a Python dictionary
parsed_dict = json.loads(input_str)

# Convert the dictionary back to a formatted JSON string with proper indentation
output_str = json.dumps(parsed_dict, indent=2)

# Print the desired output
print(output_str)

