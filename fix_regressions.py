import re

def fix_file(filepath):
    with open(filepath, 'r') as f:
        content = f.read()

    # Fix split user tag in base.html
    # Regex to find {{ request.user... }} split across lines
    content = re.sub(
        r'\{\{\s*request\.user\.get_full_name\|default:request\.user\.username\s*\}\}', 
        '{{ request.user.get_full_name|default:request.user.username }}', 
        content, 
        flags=re.DOTALL
    )
    
    # Fix split slice tag in dashboard.html
    content = re.sub(
        r'\{\{\s*project\.title\|slice:":1"\s*\}\}', 
        '{{ project.title|slice:":1" }}', 
        content, 
        flags=re.DOTALL
    )

    # General fix for any tag split across lines with significant whitespace
    # This is a bit risky if not careful, but specific targeting is safer.
    
    # Replace text-secondary with text-light (except in specific contexts if needed, but user wants max contrast)
    # We'll replace typical bootstrap text-secondary with text-light or custom class
    # content = content.replace('text-secondary', 'text-light') 

    with open(filepath, 'w') as f:
        f.write(content)
    print(f"Fixed {filepath}")

# We need to handle the specific spacing in the files
base_path = 'templates/base.html'
with open(base_path, 'r') as f:
    base_content = f.read()

# Manual fix for base.html based on typical breakdown
# The previous regex might fail if the whitespace is complex. Let's use string replacement for the exact pattern if we know it, 
# or a more robust regex.
base_content = IO_FIX = re.sub(r'\{\{\s+request\.user\.get_full_name\|default:request\.user\.username\s+\}\}', '{{ request.user.get_full_name|default:request.user.username }}', base_content)
with open(base_path, 'w') as f:
    f.write(base_content)

dashboard_path = 'templates/core/dashboard.html'
with open(dashboard_path, 'r') as f:
    dash_content = f.read()

dash_content = re.sub(r'\{\{\s+project\.title\|slice:":1"\s+\}\}', '{{ project.title|slice:":1" }}', dash_content)
with open(dashboard_path, 'w') as f:
    f.write(dash_content)

print("Regressions fixed.")
