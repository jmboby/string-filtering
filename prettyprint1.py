input = '{"a":"b","c":"d"}'

''' desired output is:
{
  "a":"b",
  "c":"d"
}
'''
# Create new output var and initialise with empty string
newoutput = ""

# Loop through input string and add desired newlines and indents to the output var via concatenating
for x in input:
    if x == '{':
        newoutput += x + "\n" + " " * 2
    if x == ',':
        newoutput += x + "\n" + " " * 2
    if x == '}':
       newoutput += "\n" + x
    else:
      newoutput += x
   
print(newoutput)