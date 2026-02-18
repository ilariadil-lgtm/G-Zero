
import re

file_path = 'templates/core/dashboard.html'

with open(file_path, 'r') as f:
    content = f.read()

# Pattern to find: {{ project.title|slice:":1" followed by newline/whitespace and closing }}
# We want to replace it with a single line version.
pattern = r'\{\{\s*project\.title\|slice:":1"\s*\n\s*\}\}'
replacement = r'{{ project.title|slice:":1" }}'

if re.search(pattern, content):
    print("Found split tag in dashboard.html.")
    fixed_content = re.sub(pattern, replacement, content)
    
    with open(file_path, 'w') as f:
        f.write(fixed_content)
    print("Fixed dashboard content written.")
else:
    print("Split tag pattern not found in dashboard.html.")
    # Debug dump
    start = content.find('project.title|slice')
    if start != -1:
        print(content[start:start+100])
