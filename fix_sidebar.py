
import re

file_path = 'templates/base.html'

with open(file_path, 'r') as f:
    content = f.read()

# Regex to find the split tag: {{ followed by newline and whitespace, then request.user...
# We want to replace it with {{ request.user... on one line.
pattern = r'\{\{\s*\n\s*(request\.user\.get_full_name\|default:request\.user\.username)\s*\}\}'
replacement = r'{{\1}}' # This keeps the inner part but might lose the 'request' if I am not careful with groups. 
# Better:
project_specific_pattern = r'<div class="small fw-bold text-nowrap text-light">\{\{\s*\n\s*request'

if re.search(project_specific_pattern, content):
    print("Found split tag.")
    # naive replace for the specific broken string
    fixed_content = re.sub(r'\{\{\s*\n\s*request', '{{ request', content)
    # also fix the closing brace if it's on a new line (it appeared to be {{ \n content }})
    # actually the grep showed:
    # <div ...>{{
    # request... }}</div>
    # so just joining the {{ and request should fix the start.
    
    with open(file_path, 'w') as f:
        f.write(fixed_content)
    print("Fixed content written.")
else:
    print("Split tag pattern not found. Content dump of relevant area:")
    start = content.find('text-light')
    if start != -1:
        print(content[start:start+150])
