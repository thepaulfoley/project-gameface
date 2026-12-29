# -*- mode: python ; coding: utf-8 -*-

toggle = Analysis(['face_control_toggle.py'])
pyz_toggle = PYZ(toggle.pure)

# Single-file executable
exe_toggle = EXE(
    pyz_toggle,
    toggle.scripts,
    toggle.binaries,
    toggle.datas,
    name='face_control_toggle',
    icon='assets/images/icon.ico',
    upx=False,
    console=False,
)
