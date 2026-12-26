[app]
title = Locker
package.name = locker
package.domain = com.example
source.dir = .
source.include_exts = py,png,jpg,kv,atlas
version = 0.1
requirements = python3,kivy,pyjnius
orientation = portrait
fullscreen = 1
android.permissions = SYSTEM_ALERT_WINDOW,FOREGROUND_SERVICE
android.api = 33
android.minapi = 24
android.ndk = 25b
android.archs = arm64-v8a
android.allow_backup = False
android.accept_sdk_license = True
android.skip_update = True
android.build_tools_version = 34.0.0

[buildozer]
log_level = 2
warn_on_root = 0
