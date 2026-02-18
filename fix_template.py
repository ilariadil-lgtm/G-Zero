
import os

file_path = 'templates/base.html'

with open(file_path, 'r') as f:
    content = f.read()

# Define the target string with the newline and indentation
target_snippet = """                    <div class="small fw-bold text-nowrap text-light">{{
                        request.user.get_full_name|default:request.user.username }}</div>"""

# Define the replacement string (single line)
replacement_snippet = """                    <div class="small fw-bold text-nowrap text-light">{{ request.user.get_full_name|default:request.user.username }}</div>"""

if target_snippet in content:
    new_content = content.replace(target_snippet, replacement_snippet)
    with open(file_path, 'w') as f:
        f.write(new_content)
    print("Successfully replaced content.")
else:
    # Fallback: try to find it with slightly different whitespace if the above failed
    import re
    regex_pattern = r'<div class="small fw-bold text-nowrap text-light">{{\s+request\.user\.get_full_name\|default:request\.user\.username }}</div>'
    
    if re.search(regex_pattern, content):
        new_content = re.sub(regex_pattern, replacement_snippet, content)
        with open(file_path, 'w') as f:
            f.write(new_content)
        print("Successfully replaced content using regex.")
    else:
        print("Target content not found. Dumping snippet for debugging:")
        start_idx = content.find('<div class="small fw-bold text-nowrap text-light">{{')
        if start_idx != -1:
            print(content[start_idx:start_idx+200])
