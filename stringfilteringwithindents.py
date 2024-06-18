input_json = '{"a":"b","e":{"f":"g"},"c":"d"}'

desired_output = ""
indent_level = 0
in_string = False

for char in input_json:
    if char == '"':
        in_string = not in_string
    
    if not in_string:
        if char == '{' or char == '[':
            desired_output += char + "\n" + " " * 2 * (indent_level + 1)
            indent_level += 1
        elif char == '}' or char == ']':
            indent_level -= 1
            desired_output += "\n" + " " * 2 * indent_level + char
        elif char == ',':
            desired_output += char + "\n" + " " * 2 * indent_level
        else:
            desired_output += char
    else:
        desired_output += char

print(desired_output)

