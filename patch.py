import streamlit
import os

path = os.path.join(os.path.dirname(streamlit.__file__), "static", "index.html")
with open(path, "r", encoding="utf-8") as f:
    content = f.read()

if '<html translate="no"' not in content:
    content = content.replace("<html", '<html translate="no"')
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)
    print("Patched successfully!")
else:
    print("Already patched!")
