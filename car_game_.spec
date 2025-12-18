# -*- mode: python ; coding: utf-8 -*-


a = Analysis(
    ['car_game\\car_game_.py'],
    pathex=[],
    binaries=[],
    datas=[
    ('car_game/images/car.png', 'images'),
    ('car_game/images/car2.png', 'images'),
    ('car_game/images/car3.png', 'images'),
    ('car_game/images/car4.png', 'images'),
    ('car_game/images/main_car.png', 'images'),
    ('car_game/images/restart_screen.png', 'images'),
    ('car_game/images/road_race.png', 'images'),
    ('car_game/music/music_screen.mp3', 'music'),
    ('car_game/fonts/Inter_18pt-Black.ttf', 'fonts'),
    ('car_game/fonts/Inter_18pt-Bold.ttf', 'fonts')
    ],
    hiddenimports=[],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    noarchive=False,
    optimize=0,
)
pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.datas,
    [],
    name='car_game_',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=False,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    icon='car_game/images/icon-racing.ico',
)

