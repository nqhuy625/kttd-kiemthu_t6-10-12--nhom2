import os
from datetime import datetime
from pathlib import Path

import pytest
from appium import webdriver
from appium.options.android import UiAutomator2Options


@pytest.fixture
def evidence_dir(request):
    path = (Path(__file__).resolve().parents[1] / 'build' / 'week11' / 'evidence'
            / f'{datetime.now():%Y%m%d-%H%M%S-%f}-{request.node.name}')
    path.mkdir(parents=True)
    return path


@pytest.fixture
def driver(evidence_dir):
    caps = {
        'platformName': 'Android', 'appium:automationName': 'UiAutomator2',
        'appium:udid': os.getenv('ANDROID_UDID', 'emulator-5554'),
        'appium:appPackage': 'com.swaglabsmobileapp', 'appium:appActivity': '.SplashActivity',
        'appium:appWaitActivity': '.MainActivity', 'appium:noReset': True,
        'appium:forceAppLaunch': True, 'appium:adbExecTimeout': 120000,
        'appium:uiautomator2ServerLaunchTimeout': 120000,
    }
    chromedriver = os.getenv('W8_CHROMEDRIVER')
    if chromedriver:
        caps['appium:chromedriverExecutable'] = str(Path(chromedriver).resolve())
    server = os.getenv('APPIUM_SERVER', 'http://127.0.0.1:4723')
    session = webdriver.Remote(server, options=UiAutomator2Options().load_capabilities(caps))
    try:
        yield session
    finally:
        session.quit()
        (evidence_dir / 'session_closed.txt').write_text('driver.quit() succeeded\n', encoding='utf-8')
