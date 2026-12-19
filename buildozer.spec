
[app]

title = BreadWorks

package.name = breadworks

package.domain = com.jarredapps.bibleapp

source.dir = .

source.include_exts = py,kv,json,png,jpg,jpeg,atlas

version = 0.1

requirements = python3,kivy,requests,plyer

orientation = portrait

fullscreen = 0

icon.filename = %(source.dir)s/assets/icon.png
presplash.filename = %(source.dir)s/assets/splash.png

android.api = 35
android.minapi = 24
android.archs = arm64-v8a

android.accept_sdk_license = True
android.skip_update = True

android.entrypoint = org.kivy.android.PythonActivity

android.permissions = INTERNET,READ_EXTERNAL_STORAGE,WRITE_EXTERNAL_STORAGE
# Python-for-Android configuration
p4a.bootstrap = sdl2
p4a.branch = develop

[buildozer]

log_level = 2

warn_on_root = 0