input = '{"a":"b","e":{"f":"g"},"c":"d"}'

''' desired output is:
{
  "a":"b",
  "e":{
    "f":"g"
  },  
  "c":"d"
}
'''

def find_second_curly_brace(s):
    first_index = s.find('{')
    if first_index == -1:
        return -1  # Return -1 if there is no '{' in the string
    
    second_index = s.find('{', first_index + 1)
    return second_index

# Example usage
example_string = "This {is a} test string with {multiple} curly braces."
index = find_second_curly_brace(input)
print(f"The second '{{' is at index: {index}")


# import re

# def find_nested_curly_braces(input):
#     pattern = re.compile(r'(\{.*?(\{(.*?).*\})*?\})')
#     matches = pattern.finditer(input)
#     for match in matches:
#         print(f"Found nested curly braces: {match.group(0)}")

# text = """This is an example {string with nested curly braces {also with curved braces } and more} stuff"""
# find_nested_curly_braces(input)

# # Create new output var and initialise with empty string
# newoutput = ""

# # Loop through input string and add desired newlines and indents to the output var via concatenating
# for x in input:
#     if x == '{':
#         newoutput += x + "\n" + " " * 2
#     if x == ',':
#         newoutput += x + "\n" + " " * 2
#     if x == '}':
#        newoutput += "\n" + x
#     else:
#       newoutput += x
   
# print(newoutput)