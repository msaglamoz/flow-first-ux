import hashlib,sys
from pathlib import Path
for f in sys.argv[1:]:print(hashlib.sha256(Path(f).read_bytes()).hexdigest(),f)
