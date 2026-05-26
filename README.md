# Share `iloveyou.py` via GitHub

This folder contains `iloveyou.py`. Follow the steps below to push it to GitHub and import it directly from the raw GitHub URL.

1) Create a new repository on GitHub (for example `iloveyou`).

2) From this folder, run these commands (replace `<username>` and `<repo>`):

```bash
git init
git add iloveyou.py README.md import_helper.py
git commit -m "Add iloveyou and helper"
git branch -M main
git remote add origin https://github.com/<username>/<repo>.git
git push -u origin main
```

3) Once pushed, the raw file URL will be:

```
https://raw.githubusercontent.com/<username>/<repo>/main/iloveyou.py
```

Replace `<username>` and `<repo>` with your GitHub username and the repository name.

Examples: how to import the file at runtime using the raw URL

```python
# Use the helper in import_helper.py (downloaded to this repo)
from import_helper import import_from_github
mod = import_from_github('<username>', '<repo>')
# now use mod (module object) or insert into sys.modules to `import iloveyou`
```

Alternative: make a Python package and `pip install git+https://github.com/<username>/<repo>.git`.

See `import_helper.py` for a safe helper that loads a Python module from the raw URL.
