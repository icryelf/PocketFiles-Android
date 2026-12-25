"""Verify the Android release and generate the matching public update manifest."""
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import zipfile

CERT = "75016d061942149b8572f3a05b7a7e51fee09519970e462dc1b3ff77b293e385"
PACKAGE = "dev.filebrowser.pocket"
REPO = "icryelf/PocketFiles-Android"


def require(condition, message):
    if not condition:
        raise SystemExit(message)


def verify(apk, tag):
    require(re.fullmatch(r"v[0-9]+\.[0-9]+\.[0-9]+", tag), "Invalid version tag")
    version = tag[1:]
    require(apk.name == f"PocketFiles-{version}.apk", "Unexpected APK filename")
    sdk = os.environ.get("ANDROID_HOME") or os.environ["ANDROID_SDK_ROOT"]
    tools = Path(sdk) / "build-tools" / "35.0.0"

    def run(tool, *args):
        path = tools / (tool + (".bat" if tool == "apksigner" else ".exe") if os.name == "nt" else tool)
        return subprocess.check_output([str(path), *args, str(apk)], text=True, encoding="utf-8", errors="replace")

    signer = run("apksigner", "verify", "--print-certs")
    require(re.findall(r"Signer #\d+ certificate SHA-256 digest: ([0-9a-f]+)", signer) == [CERT], "Unexpected signing certificate")
    run("zipalign", "-c", "-P", "16", "4")
    metadata = run("aapt", "dump", "badging")
    identity = re.search(r"package: name='([^']+)' versionCode='(\d+)' versionName='([^']+)'", metadata)
    require(identity and identity[1] == PACKAGE and identity[3] == version, "Package or version mismatch")
    require("application-debuggable" not in metadata, "Debug builds cannot be published")
    size = apk.stat().st_size
    require(0 < size <= 256 * 1024 * 1024, "Invalid APK size")
    with zipfile.ZipFile(apk) as archive:
        require(not any(n.lower().endswith((".keystore", ".jks", ".pem", ".p12")) for n in archive.namelist()), "Unexpected key material")
    notes = Path("CHANGELOG.md").read_text(encoding="utf-8").strip().split("\n# ", 1)[0]
    require(notes.startswith("# " + version + "\n"), "Please update CHANGELOG.md")
    description = notes.split("\n", 1)[1].strip()
    require(0 < len(description) <= 8000, "Invalid release notes length")
    return dict(packageName=PACKAGE, versionCode=int(identity[2]), versionName=version,
                apkUrl=f"https://github.com/{REPO}/releases/download/{tag}/{apk.name}",
                apkBytes=size, sha256=hashlib.sha256(apk.read_bytes()).hexdigest(), description=description)


if __name__ == "__main__":
    apk = Path(sys.argv[1]).resolve()
    release = verify(apk, sys.argv[2])
    apk.with_name("version.json").write_text(json.dumps(release, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("Verified", apk.name, release["sha256"])
