"""Construieste thunderlook.xpi din fisierele extensie/ urmarite de git si scrie updates.json
pentru versiunea din manifest (actualizarile automate de pe GitHub Releases).

Folosire, din radacina repo-ului:  python tools/build.py
Apoi: commit, push si  gh release create v<versiune> thunderlook.xpi
"""
import hashlib, json, os, subprocess, zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REPO = "avram-florin/thunderbird-outlook-theme"
os.chdir(ROOT)

manifest = json.load(open("extensie/manifest.json", encoding="utf-8"))
version = manifest["version"]
gecko = manifest["browser_specific_settings"]["gecko"]

files = subprocess.check_output(["git", "ls-files", "extensie"], text=True).split()
with zipfile.ZipFile("thunderlook.xpi", "w", zipfile.ZIP_DEFLATED) as z:
    for f in files:
        z.write(f, f[len("extensie/"):])

digest = hashlib.sha256(open("thunderlook.xpi", "rb").read()).hexdigest()
compat = {"strict_min_version": gecko["strict_min_version"]}
if "strict_max_version" in gecko:
    compat["strict_max_version"] = gecko["strict_max_version"]
updates = {
    "addons": {
        gecko["id"]: {
            "updates": [
                {
                    "version": version,
                    "update_link": f"https://github.com/{REPO}/releases/download/v{version}/thunderlook.xpi",
                    "update_hash": f"sha256:{digest}",
                    "applications": {"gecko": compat},
                }
            ]
        }
    }
}
with open("updates.json", "w", encoding="utf-8", newline="\n") as f:
    json.dump(updates, f, indent=2)
    f.write("\n")

# verificari: arhiva intreaga, manifestul din xpi are aceeasi versiune si update_url
with zipfile.ZipFile("thunderlook.xpi") as z:
    assert z.testzip() is None
    packed = json.loads(z.read("manifest.json"))
    assert packed["version"] == version
    assert packed["browser_specific_settings"]["gecko"].get("update_url", "").endswith("/updates.json")
print(f"thunderlook.xpi {version}, {len(files)} fisiere, sha256 {digest}")
