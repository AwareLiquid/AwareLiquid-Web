import re
import sys

path = "/root/M1/deploy/Caddyfile"
source = open(path).read()

old = r"@noext not path_regexp \.(html|css|js|png|xml|ico|json|txt)$"
new = r"@noext not path_regexp \.(html|css|js|png|xml|ico|json|txt|exe|dmg|zip|pdf)$"

if new in source:
    print("DOWNLOAD_EXT_ALREADY_PATCHED")
    sys.exit(0)

if old in source:
    source = source.replace(old, new)
else:
    # Match the line even if the extension list changes later.
    pattern = re.compile(r"@noext not path_regexp \\\.\([^)]*\)\$")
    source, count = pattern.subn(new, source)
    if count == 0:
        print("PATTERN_NOT_FOUND")
        sys.exit(1)

open(path, "w").write(source)
print("DOWNLOAD_EXT_PATCHED")
