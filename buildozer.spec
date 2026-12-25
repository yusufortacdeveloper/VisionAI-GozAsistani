[app]
title = Goz Asistani
package.name = gozasistani
package.domain = org.okul
source.dir = .
source.include_exts = py,png,jpg,kv,atlas,pt
version = 1.0
requirements = python3,kivy,opencv,numpy,ultralytics,plyer,android
orientation = portrait
fullscreen = 0
android.permissions = CAMERA,INTERNET
android.api = 33
android.minapi = 24
android.archs = arm64-v8a

[buildozer]
log_level = 2
warn_on_root = 1
