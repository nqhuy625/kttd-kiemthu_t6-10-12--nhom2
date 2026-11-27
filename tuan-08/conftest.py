"""Fixture tuần 8; không thay đổi cấu hình của bài tuần 6/7."""
import json
import os
from datetime import datetime
from pathlib import Path

import pytest
from appium import webdriver
from appium.options.android import UiAutomator2Options

ROOT = Path(__file__).resolve().parents[1]
PACKAGE = 'com.swaglabsmobileapp'


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    setattr(item, f'rep_{report.when}', report)


@pytest.fixture
def evidence_dir(request):
    base = Path(os.environ.get('W8_EVIDENCE_DIR', str(ROOT / 'build' / 'week08-integration' / 'evidence')))
    path = base / (datetime.now().strftime('%Y%m%d-%H%M%S-%f') + '-' + request.node.name)
    path.mkdir(parents=True, exist_ok=True)
    return path


@pytest.fixture
def android(request, evidence_dir):
    chromedriver = Path(os.environ.get(
        'W8_CHROMEDRIVER', str(ROOT / 'build' / 'week08-inspection' / 'chromedriver109' / 'chromedriver.exe')
    )).resolve()
    if not chromedriver.is_file():
        raise FileNotFoundError('Thiếu ChromeDriver: đặt W8_CHROMEDRIVER tới file tương thích Android WebView. ' + str(chromedriver))
    server = os.environ.get('APPIUM_SERVER', 'http://127.0.0.1:4723')
    caps = {
        'platformName': 'Android', 'appium:automationName': 'UiAutomator2',
        'appium:deviceName': 'A4_API33',
        'appium:udid': os.environ.get('ANDROID_UDID', 'emulator-5554'),
        'appium:appPackage': PACKAGE, 'appium:appActivity': '.SplashActivity',
        'appium:appWaitActivity': '.MainActivity', 'appium:noReset': True,
        'appium:forceAppLaunch': True, 'appium:newCommandTimeout': 180,
        'appium:adbExecTimeout': 120000, 'appium:uiautomator2ServerLaunchTimeout': 120000,
        'appium:chromedriverExecutable': str(chromedriver),
    }
    driver = None
    result = {'server': server, 'chromedriver': str(chromedriver), 'session_closed': False}
    try:
        driver = webdriver.Remote(server, options=UiAutomator2Options().load_capabilities(caps))
        result.update(session_id=driver.session_id, capabilities=driver.capabilities)
        print(f'\nSESSION: {driver.session_id}', flush=True)
        yield driver
    except Exception as error:
        result['session_error'] = repr(error)
        raise
    finally:
        report = getattr(request.node, 'rep_call', None)
        result['test_outcome'] = report.outcome if report else 'setup_failed'
        try:
            if driver is not None:
                if report is None or report.failed:
                    try:
                        (evidence_dir / 'failure-source.txt').write_text(driver.page_source, encoding='utf-8')
                        driver.save_screenshot(str(evidence_dir / 'failure.png'))
                    except Exception as error:
                        result['evidence_error'] = repr(error)
                driver.quit()
                result['session_closed'] = True
                print('Session closed.', flush=True)
        except Exception as error:
            result['quit_error'] = repr(error)
            raise
        finally:
            (evidence_dir / 'session.json').write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding='utf-8')
            print(f'Evidence: {evidence_dir}', flush=True)
