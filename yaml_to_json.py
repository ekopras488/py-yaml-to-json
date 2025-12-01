# Convert a YAML file to JSON.
import sys, json, pathlib, subprocess

try:
    import yaml  # type: ignore
except Exception:
    subprocess.check_call([sys.executable, "-m", "pip", "install", "pyyaml"])
    import yaml  # type: ignore

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: python yaml_to_json.py input.yaml output.json")
        raise SystemExit(1)
    src = pathlib.Path(sys.argv[1])
    dst = pathlib.Path(sys.argv[2])
    if not src.exists():
        raise SystemExit(f"File not found: {src}")
    data = yaml.safe_load(src.read_text(encoding="utf-8"))
    dst.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"Wrote JSON -> {dst}")
