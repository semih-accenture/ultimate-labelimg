import os
import shutil
import subprocess
import zipfile
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
DIST = ROOT / 'dist'
APP = DIST / 'ultimate_labelimg.app'
PACKAGE = DIST / 'ultimate_labelimg_gatekeeper_safe'
ZIP_PATH = DIST / 'ultimate_labelimg_gatekeeper_safe.zip'


def run(command):
    subprocess.run(command, cwd=ROOT, check=True)


def main():
    if os.uname().machine != 'arm64':
        raise SystemExit('This build script currently supports Apple Silicon Macs only.')

    shutil.rmtree(DIST, ignore_errors=True)
    launcher = ROOT / 'build_launcher.py'
    launcher.write_text(
        "from ultimate_labelimg.labelImg import main\n\n"
        "if __name__ == '__main__':\n"
        "    main()\n",
        encoding='utf-8',
    )

    run([
        'python3',
        '-m',
        'PyInstaller',
        '--noconfirm',
        '--clean',
        '--windowed',
        '--name',
        'ultimate_labelimg',
        '--paths',
        str(ROOT),
        '--hidden-import',
        'lxml',
        '--hidden-import',
        'PIL',
        '--hidden-import',
        'PyQt5',
        str(launcher),
    ])
    launcher.unlink()

    subprocess.run(['codesign', '--force', '--deep', '--sign', '-', str(APP)], check=False)
    PACKAGE.mkdir(parents=True)
    shutil.copytree(APP, PACKAGE / APP.name)

    installer = PACKAGE / 'Install Ultimate LabelImg.command'
    installer.write_text(
        '''#!/bin/bash
set -e
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
SOURCE_APP="$SCRIPT_DIR/ultimate_labelimg.app"
DEST_APP="$HOME/Applications/ultimate_labelimg.app"

if [ "$(uname -m)" != "arm64" ]; then
  osascript -e 'display alert "Unsupported Mac" message "This build supports Apple Silicon Macs only." as warning'
  exit 1
fi

mkdir -p "$HOME/Applications"
rm -rf "$DEST_APP"
ditto "$SOURCE_APP" "$DEST_APP"
xattr -dr com.apple.quarantine "$DEST_APP" 2>/dev/null || true
codesign --force --deep --sign - "$DEST_APP" 2>/dev/null || true
spctl --add "$DEST_APP" 2>/dev/null || true
open "$DEST_APP"
''',
        encoding='utf-8',
    )
    installer.chmod(0o755)

    with zipfile.ZipFile(ZIP_PATH, 'w', zipfile.ZIP_DEFLATED) as archive:
        for path in PACKAGE.rglob('*'):
            archive.write(path, path.relative_to(DIST))

    print(ZIP_PATH)


if __name__ == '__main__':
    main()
