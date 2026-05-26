"""Helper to import a Python file from a GitHub raw URL.

Usage:
    from import_helper import import_from_github
    mod = import_from_github('username', 'repo')

This loads `iloveyou.py` (or another path) from the repo's `main` branch and
returns it as a module object.
"""
import sys
import types
import urllib.request

def import_from_github(username, repo, path='iloveyou.py', branch='main', module_name=None, timeout=15):
    """Download Python source from GitHub raw URL and return as a module.

    Returns the loaded module object. Does not permanently modify files on disk.
    """
    if module_name is None:
        module_name = path.rsplit('/', 1)[-1].rsplit('.', 1)[0]

    url = f"https://raw.githubusercontent.com/{username}/{repo}/{branch}/{path}"
    req = urllib.request.Request(url, headers={'User-Agent': 'python-urllib'})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        source = resp.read()

    # Create a new module and execute the source in its namespace
    module = types.ModuleType(module_name)
    module.__file__ = url
    code = compile(source, url, 'exec')
    exec(code, module.__dict__)

    # Optionally register in sys.modules for standard imports
    sys.modules[module_name] = module
    return module

if __name__ == '__main__':
    import argparse
    parser = argparse.ArgumentParser(description='Quick test import from GitHub raw URL')
    parser.add_argument('username')
    parser.add_argument('repo')
    parser.add_argument('--path', default='iloveyou.py')
    parser.add_argument('--branch', default='main')
    args = parser.parse_args()
    m = import_from_github(args.username, args.repo, path=args.path, branch=args.branch)
    print(f"Loaded module: {m.__name__} from {m.__file__}")
