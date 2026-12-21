<p align="center">
   <h1>BreadWorks</h1>
   <img src="assets/icon.png" alt="BreadWorks Logo" width="300" height="300">
</p>

<p align="center">
  <img alt="Github top language" src="https://img.shields.io/github/languages/top/jarred-new/BreadWorks?color=56BEB8">
  <img alt="Github language count" src="https://img.shields.io/github/languages/count/jarred-new/BreadWorks?color=56BEB8">
  <img alt="Repository size" src="https://img.shields.io/github/repo-size/jarred-new/BreadWorks?color=56BEB8">
  <img alt="License" src="https://img.shields.io/github/license/jarred-new/BreadWorks?color=56BEB8">
</p>

## ❓️ What is BreadWorks?

BreadWorks displays a carousel of Bible verses and lets you export the current
verse card as a PNG image. It is built with Kivy and runs on Windows and
Android.

## ✨️ Features

- Three verse cards that can be browsed with the carousel.
- Bible translation selection.
- Optional random-verse filtering by testament or book ID. Leave the field
  blank for any book, enter `OT` or `NT` for a testament, or use one or more
  comma-separated IDs such as `MAT,MRK`. IDs are listed by the
  [Bible API](https://bible-api.com/data/kjv).
- Export the current verse card to a PNG file on desktop or Android.
- Appearance and carousel settings.

Verse retrieval requires an internet connection and uses
[bible-api.com](https://bible-api.com/).

## 📥 Downloads

Tagged releases are built for Windows x64 and Android arm64 by GitHub Actions.
Windows releases include a standalone ZIP and an Inno Setup installer. The
Android APK is debug-signed for direct installation; it is not signed for
Google Play distribution.

## ▶️ Run from source

Use Python 3.11 and install the dependencies:

```powershell
python -m pip install -r requirements.txt
python main.py
```

For Android, build the debug APK with Buildozer:

```bash
buildozer -v android debug
```

See `buildozer.spec` and the Android GitHub Actions workflow for the Android
SDK and build prerequisites.

## 🔖 Release

Push a version tag such as `v1.0.0` to build both platform packages and publish
them as GitHub release assets. The Windows ZIP contains the standalone
distribution folder; extract it before running `BreadWorks.exe`.

# 📝 License
This app is licensed under the **MIT License**, for more details, [click here](LICENSE.txt)
