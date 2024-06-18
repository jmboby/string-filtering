def find_nested_braces(data):
  """
  Finds the starting and ending indices of nested curly braces within a JSON string.

  Args:
      data: The input JSON string.

  Returns:
      A list of tuples where each tuple represents (start_index, end_index) of a nested curly brace pair.
  """
  nested_braces = []
  stack = []
  for i, char in enumerate(data):
    if char == "{":
      stack.append(i)
    elif char == "}":
      if stack:
        start_index = stack.pop()
        nested_braces.append((start_index, i))
  return nested_braces

input_json = '{"a":"b","e":{"f":"g"},"c":"d"}'
nested_indices = find_nested_braces(input_json)

print(nested_indices)

