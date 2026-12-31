# Ultimate LabelImg

Ultimate LabelImg is a PyQt5 image annotation and review tool based on LabelImg.

## Install

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -e .
```

## Run

```bash
ultimate_labelimg
ultimate_labelimg /path/to/images
```

## Rework file

Opening an image folder creates `<folder_name>_rework.txt`. Rows use:

```text
image.jpg |M,W |comment |MAIN OBJECT IN THE HAND |OPEN |M=CLASS NAME,W=OTHER CLASS
```

## macOS build

```bash
python -m pip install pyinstaller
python scripts/build_macos.py
```

The build creates an Apple-Silicon `.app` and a direct-share ZIP in `dist/`.
