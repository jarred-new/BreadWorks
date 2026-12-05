[app]
title = BreadWorks
package.name = breadworks
package.domain = com.jarredapps.bibleapp
source.dir = .
source.include_exts = py,kv,png,jpg,atlas
version = 0.1
requirements = python3,kivy
orientation = portrait
fullscreen = 0
android.api = 35
android.minapi = 24
android.archs = arm64-v8a
android.accept_sdk_license = True
android.entrypoint = org.kivy.android.PythonActivity
android.permissions = INTERNET,READ_EXTERNAL_STORAGE,WRITE_EXTERNAL_STORAGE
p4a.bootstrap = sdl2
# master is already the stable default.
p4a.branch = master

[buildozer]
log_level = 2
warn_on_root = 0