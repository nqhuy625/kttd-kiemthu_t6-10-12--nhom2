"""Select one or both AVD profiles and manage Appium sessions."""
import os
from datetime import datetime
from pathlib import Path

import pytest
from appium import webdriver
from appium.options.android import UiAutomator2Options


AVDS = ('avd1', 'avd2')


def pytest_addoption(parser):
    parser.addoption('--avd', choices=(*AVDS, 'all'), default='all')


def pytest_generate_tests(metafunc):
    if 'avd' in metafunc.fixturenames:
        selected = metafunc.config.getoption('--avd')
        profiles = AVDS if selected == 'all' else (selected,)
        metafunc.parametrize('avd', profiles, ids=profiles)


@pytest.fixture
def evidence_dir(avd, request):
    folder = (Path(__file__).resolve().parent / 'reports' / 'evidence' / avd
              / f'{datetime.now():%Y%m%d-%H%M%S-%f}-{request.node.originalname}')
    folder.mkdir(parents=True)
    return folder


@pytest.fixture
def driver(avd, evidence_dir):
    prefix = f'W10_{avd.upper()}'
    udid = os.getenv(f'{prefix}_UDID')
    version = os.getenv(f'{prefix}_ANDROID')
    if not udid or not version:
        pytest.fail(f'Set {prefix}_UDID and {prefix}_ANDROID before running {avd}')
    caps = {
        'platformName': 'Android',
        'appium:automationName': 'UiAutomator2',
        'appium:udid': udid,
        'appium:platformVersion': version,
        'appium:appPackage': 'com.swaglabsmobileapp',
        'appium:appActivity': '.SplashActivity',
        'appium:appWaitActivity': '.MainActivity',
        'appium:noReset': True,
        'appium:forceAppLaunch': True,
        'appium:adbExecTimeout': 120000,
        'appium:uiautomator2ServerLaunchTimeout': 120000,
    }
    server = os.getenv(f'{prefix}_SERVER', os.getenv('APPIUM_SERVER', 'http://127.0.0.1:4723'))
    session = webdriver.Remote(server, options=UiAutomator2Options().load_capabilities(caps))
    try:
        print(f'{avd} | {udid} | Android {version} | SESSION: {session.session_id}', flush=True)
        yield session
    finally:
        session.quit()
        (evidence_dir / 'session_closed.txt').write_text('driver.quit() succeeded\n', encoding='utf-8')
        print('Session closed.', flush=True)
