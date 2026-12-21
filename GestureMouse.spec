# -*- mode: python ; coding: utf-8 -*-
# Build:  pyinstaller --noconfirm GestureMouse.spec
# One exe runs both the launcher window and (with --gesture) the camera loop.
from PyInstaller.utils.hooks import collect_all
import comtypes.client

# Pre-generate the Windows speech (SAPI) wrapper so the app doesn't have to write it
# into %TEMP% on first run (a half-written cache there breaks voice output).
comtypes.client.GetModule(r'C:\Windows\System32\Speech\Common\sapi.dll')

datas, binaries, hiddenimports = [], [], []
for pkg in ('mediapipe', 'cv2', 'customtkinter', 'pyttsx3', 'speech_recognition', 'pyjokes', 'wikipedia', 'comtypes'):
    d, b, h = collect_all(pkg)
    datas += d; binaries += b; hiddenimports += h

hiddenimports += ['gesture', 'pyttsx3.drivers.sapi5', 'comtypes.client', 'pywhatkit']

a = Analysis(
    ['src\\app.py'],
    pathex=['src'],
    binaries=binaries,
    datas=datas,
    hiddenimports=hiddenimports,
    # keep matplotlib: mediapipe drawing_utils imports it
    excludes=['IPython', 'jax', 'tensorflow', 'torch'],
)
# mediapipe's DLL fails to load ("DLL initialization routine failed") with the older
# VC++ runtime that python/opencv bring along, so bundle this PC's newer System32 copy.
import os
_sys32 = os.path.join(os.environ['WINDIR'], 'System32')
_crt = ('msvcp140.dll', 'vcruntime140.dll', 'vcruntime140_1.dll')
a.binaries = [b for b in a.binaries if b[0].lower() not in _crt]
a.binaries += [(n, os.path.join(_sys32, n), 'BINARY') for n in _crt]

pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    [],
    exclude_binaries=True,
    name='GestureMouse',
    console=False,
    upx=False,
)
coll = COLLECT(exe, a.binaries, a.datas, upx=False, name='GestureMouse')
