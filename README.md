# Mobile test automation framework (Appium, Python, pytest)

[![android-tests](https://github.com/shashimittewad9/appium-mobile-framework/actions/workflows/android-emulator.yml/badge.svg)](https://github.com/shashimittewad9/appium-mobile-framework/actions/workflows/android-emulator.yml)
[![Allure report](https://img.shields.io/badge/Allure-live%20report-orange)](https://shashimittewad9.github.io/appium-mobile-framework/)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

**Live test report:** https://shashimittewad9.github.io/appium-mobile-framework/ (updated after every run on `main` and every night)

Native mobile app tests with **Appium** and **pytest**, run on an Android emulator inside
GitHub Actions, so no laptop, Mac or physical phone is needed. The app under test is the
public Sauce Labs sample shopping app.

## What it shows

| Area | How |
|---|---|
| Screen Object Model | `screens/`: one class per screen, accessibility-id locators that work on Android and iOS |
| Driver factory | `utils/driver_factory.py` builds the session from per-platform capabilities |
| Cross-platform config | `config/android.json` and `config/ios.json`, picked with `PLATFORM=` |
| Explicit waits | `WebDriverWait` everywhere, implicit wait off |
| Gestures | W3C touch actions for swipe and scroll (`utils/gestures.py`) |
| Data-driven tests | Login cases and checkout details from `test_data.json` |
| End-to-end flow | Log in, add to cart, cart, checkout details, overview, order confirmation |
| Failure evidence | Screenshot and page source attached to Allure |
| CI | Android emulator (API 34) in GitHub Actions with Appium and UiAutomator2; nightly run; Allure report with trend published to GitHub Pages |

## Project structure

```
appium-mobile-framework/
├── apps/                # the app file is downloaded here in CI
├── config/              # android.json, ios.json, settings.py
├── screens/             # base, login, products, cart and checkout screens
├── scripts/             # run_android_tests.sh (starts Appium, runs tests, stops Appium)
├── tests/               # login, products, cart and checkout tests
├── utils/               # driver factory, gestures, logger
├── conftest.py          # driver fixture, screenshot on failure
├── test_data.json
└── .github/workflows/android-emulator.yml
```

## Run it locally

You need **Python 3.11+**, **Node.js 20+**, **Java 17+**, and **Android Studio** with an emulator
(or an Android phone with USB debugging on). This works on Windows, macOS and Linux.

**1. Get the code and install**

```bash
git clone https://github.com/shashimittewad9/appium-mobile-framework.git
cd appium-mobile-framework
python -m venv .venv
# Windows: .venv\Scripts\Activate.ps1     macOS or Linux: source .venv/bin/activate
pip install -r requirements.txt
npm install -g appium
appium driver install uiautomator2
```

**2. Get the app**

Download the Android `.apk` from the
[Sauce Labs sample app releases](https://github.com/saucelabs/sample-app-mobile/releases) and save
it as `apps/sample-app.apk`.

**3. Start an emulator and Appium**

Start an emulator from Android Studio's Device Manager (check it with `adb devices`), then in a
second terminal:

```bash
appium
```

**4. Run the tests**

```bash
pytest              # Android (default)
pytest -m smoke     # quick checks
```

Report: `allure serve reports/allure-results` (needs the
[Allure CLI](https://allurereport.org/docs/install/)).

## CI

Every push to `main`, and a nightly run at 7:00 IST, starts an Android emulator in GitHub Actions,
installs Appium, downloads the app and runs the suite. The Allure report, with screenshots and page
source for any failure, is published to [GitHub Pages](https://shashimittewad9.github.io/appium-mobile-framework/).

To run one group by hand: **Actions** > **android-tests** > **Run workflow**, and type `smoke` or
`regression`.

## iOS

`config/ios.json` is ready for the XCUITest driver (`PLATFORM=ios pytest`). iOS needs macOS with
Xcode, so the next step is a `macos-latest` GitHub Actions job with the iOS simulator.

## Author

Shashikant Mittewad, Senior SDET / QA Automation Engineer
[Portfolio](https://shashimittewad9.github.io/) · [LinkedIn](https://www.linkedin.com/in/shashikant-mittewad)

## License

MIT, see [LICENSE](LICENSE).
