"""Linux pilot. MIT. Never overwrite an existing rule."""
import argparse
from pathlib import Path
import tempfile, os, sys

base = Path(__file__).resolve().parent
paths = {"codex": ".codex/AGENTS.md", "kilo": ".config/kilo/AGENTS.md",
         "cline": "Documents/Cline/Rules/exeteos-governance.md"}
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("action", choices=["inspect", "install", "verify", "uninstall"])
parser.add_argument("--agent", choices=paths, required=True)
parser.add_argument("--dry-run", action="store_true")
args = parser.parse_args()
target = Path.home() / paths[args.agent]
entry = base / "AGENTS.md"
print(entry, "=>", target)
if not sys.platform.startswith("linux") or os.geteuid() == 0:
    sys.exit("Use a regular Linux account.")
if target.is_symlink() or target.parent.resolve() != target.parent:
    sys.exit("Refusing symbolic links.")
if not target.parent.is_dir():
    sys.exit("Missing rules directory. Check the client configuration first.")
for f in [entry, base / "profile.toml"]:
    if not f.is_file():
        sys.exit("Missing: " + str(f))
template = (base / "adapters" / args.agent / "rules.md").read_text(encoding="utf-8")
if template.count("{{ENTRY}}") != 1 or not str(entry).isprintable():
    sys.exit("Invalid template or path.")
data = template.replace("{{ENTRY}}", str(entry)).encode()
if target.exists() and not target.is_file():
    sys.exit("Not a regular file.")
state = "absent" if not target.exists() else ("match" if target.read_bytes() == data else "different")
print(state)
if args.action == "inspect":
    sys.exit(0)
if args.action == "verify":
    sys.exit(0 if state == "match" else 1)
if state == "different":
    sys.exit("Existing custom rules: review manually. No changes.")
if args.dry_run:
    print("Dry run:", args.action)
elif args.action == "install" and state == "absent":
    # Publish a complete file without replacing a competing writer.
    with tempfile.NamedTemporaryFile(dir=target.parent) as tmp:
        tmp.write(data)
        tmp.flush()
        os.fsync(tmp.fileno())
        os.link(tmp.name, target)
    print("Installed")
elif args.action == "uninstall" and state == "match":
    target.unlink()
    print("Removed matching rules")
