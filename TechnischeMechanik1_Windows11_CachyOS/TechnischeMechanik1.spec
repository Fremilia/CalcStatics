from PyInstaller.utils.hooks import collect_all

ct_datas, ct_binaries, ct_hiddenimports = collect_all("customtkinter")
mpl_datas, mpl_binaries, mpl_hiddenimports = collect_all("matplotlib")

a = Analysis(
    ["Frontend.py"], pathex=[],
    binaries=ct_binaries + mpl_binaries,
    datas=ct_datas + mpl_datas + [("fonts", "fonts")],
    hiddenimports=ct_hiddenimports + mpl_hiddenimports,
    hookspath=[], hooksconfig={}, runtime_hooks=[], excludes=[], noarchive=False,
)
pyz = PYZ(a.pure)
exe = EXE(
    pyz, a.scripts, a.binaries, a.datas, [],
    name="TechnischeMechanik1", debug=False, bootloader_ignore_signals=False,
    strip=False, upx=False, console=False, disable_windowed_traceback=False,
)
