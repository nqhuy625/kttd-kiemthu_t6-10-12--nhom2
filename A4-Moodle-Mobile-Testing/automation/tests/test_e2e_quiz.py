"""E2E-01 (A4MM-TC-121): complete the Moodle Mobile automation quiz."""
import json
import os
import re
from datetime import datetime
from decimal import Decimal
from pathlib import Path
from xml.etree import ElementTree

from appium import webdriver
from appium.options.android import UiAutomator2Options
from appium.webdriver.common.appiumby import AppiumBy
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.support.ui import WebDriverWait

PROJECT = Path(__file__).resolve().parents[2]
QUIZ = json.loads((PROJECT / "test-data" / "quiz_data.json").read_text(encoding="utf-8"))
FIELD_NAMES = {
    "site": ("Your site", "Your site https://campus.example.edu", "Site address"),
    "username": ("Username", "Username Username"),
    "password": ("Password",),
}
GRADE = re.compile(r"(\d+(?:[.,]\d+)?)\s*(?:out of|/)\s*(\d+(?:[.,]\d+)?)", re.I)


def configuration():
    """Read the KEY=value format used by this project's .env.example."""
    values = {}
    env_file = PROJECT.parent / ".env"
    if env_file.is_file():
        for line in env_file.read_text(encoding="utf-8-sig").splitlines():
            key, separator, value = line.partition("=")
            if separator and key.strip() and not key.lstrip().startswith("#"):
                value = value.strip()
                if len(value) >= 2 and value[0] in ('"', "'") and value[-1] == value[0]:
                    value = value[1:-1]
                values[key.strip()] = value
    keys = (
        "MOODLE_SITE_URL", "MOODLE_USERNAME", "MOODLE_PASSWORD",
        "MOODLE_COURSE", "MOODLE_QUIZ", "APPIUM_SERVER_URL", "ANDROID_UDID",
    )
    settings = {key: os.environ.get(key, values.get(key, "")) for key in keys}
    missing = [key for key in keys if not settings[key]]
    assert not missing, f"Missing configuration: {', '.join(missing)}"
    assert settings["MOODLE_USERNAME"] == "auto_student", "Use the dedicated Automation student"
    assert settings["MOODLE_COURSE"] == "A4 - Software Testing Automation", "Use A4-AUTOMATION"
    assert settings["MOODLE_QUIZ"] == QUIZ["quiz_name"], "Configured quiz does not match test data"
    return settings


def xpath_literal(value):
    if "'" not in value:
        return f"'{value}'"
    if '"' not in value:
        return f'"{value}"'
    separator = f", {chr(34)}'{chr(34)}, "
    return "concat(" + separator.join(f"'{part}'" for part in value.split("'")) + ")"


def label_condition(labels, attribute_names=("text", "content-desc", "hint")):
    terms = [
        f"translate(normalize-space(@{attribute}), 'ABCDEFGHIJKLMNOPQRSTUVWXYZ', "
        f"'abcdefghijklmnopqrstuvwxyz') = {xpath_literal(label.lower())}"
        for label in labels
        for attribute in attribute_names
    ]
    return " or ".join(terms)


class MoodleApp:
    def __init__(self, driver, folder):
        self.driver = driver
        self.folder = folder
        self.wait = WebDriverWait(driver, 20)

    def find(self, *labels, timeout=20, scroll=False, click_ready=False):
        predicate = label_condition(labels)
        target = f"//*[{predicate}]"
        if click_ready:
            target += "/ancestor-or-self::*[@clickable='true'][1]"

        def visible(driver):
            for element in driver.find_elements(AppiumBy.XPATH, target):
                if element.is_displayed() and element.is_enabled():
                    return element
            return False

        if scroll and not visible(self.driver):
            for label in labels:
                selector = (
                    'new UiScrollable(new UiSelector().scrollable(true).instance(0))'
                    f'.setMaxSearchSwipes(6).scrollIntoView(new UiSelector().text({json.dumps(label)}))'
                )
                if self.driver.find_elements(AppiumBy.ANDROID_UIAUTOMATOR, selector):
                    break
        return WebDriverWait(self.driver, timeout).until(visible, f"Missing UI label: {labels}")

    def tap(self, *labels, scroll=False):
        self.find(*labels, scroll=scroll, click_ready=True).click()

    def enter(self, field, value):
        predicate = label_condition(FIELD_NAMES[field])
        target = f"//android.widget.EditText[{predicate}]"
        if field == "password":
            target += " | //android.widget.EditText[@password='true']"
        element = self.wait.until(
            lambda d: next(iter(d.find_elements(AppiumBy.XPATH, target)), None),
            f"Input not found: {field}",
        )
        element.clear()
        element.send_keys(value)
        if self.driver.is_keyboard_shown():
            self.driver.hide_keyboard()

    def source(self):
        return ElementTree.fromstring(self.driver.page_source)

    def screenshot(self, name):
        self.driver.save_screenshot(str(self.folder / f"{name}.png"))

    def completion_marker(self, quiz, status):
        # Require the Quiz label and marker in the same activity subtree.
        quiz_match = label_condition((quiz, f"{quiz}, Quiz"))
        status_match = label_condition((status,))
        locator = (
            f"//*[{quiz_match}]/ancestor::*[starts-with(@resource-id, 'core-course-module-')]"
            f"[1]//*[{status_match}]"
        )
        self.wait.until(
            lambda d: any(e.is_displayed() for e in d.find_elements(AppiumBy.XPATH, locator)),
            f"{quiz} does not show {status}",
        )

    def login(self, settings):
        entry = self.find(*FIELD_NAMES["site"], *FIELD_NAMES["username"], "Accounts")
        if entry.text.strip() == "Accounts":
            self.tap("Add")
        if not self.driver.find_elements(
            AppiumBy.XPATH, f"//android.widget.EditText[{label_condition(FIELD_NAMES['username'])}]"
        ):
            self.enter("site", settings["MOODLE_SITE_URL"])
            self.tap("Connect!", "Connect to your site", "Connect")
        self.enter("username", settings["MOODLE_USERNAME"])
        self.enter("password", settings["MOODLE_PASSWORD"])
        self.tap("Log in")
        self.find("Course overview", f"Course name {settings['MOODLE_COURSE']}")

    def answer_questions(self):
        remaining = list(QUIZ["questions"])
        while remaining:
            question_label = self.find(*(question["question"] for question in remaining))
            displayed = question_label.text or question_label.get_attribute("content-desc")
            question = next(item for item in remaining if item["question"] == displayed.strip())
            answer = question["correct_answer"]
            self.tap(answer, *(f"{letter}. {answer}" for letter in "abcdef"), scroll=True)
            remaining.remove(question)
            if remaining:
                self.tap("Next", "Next page", scroll=True)

    def finished_attempt(self):
        """Read Grade from the open attempt review, excluding raw Points."""
        labels = [
            (node.get("text") or node.get("content-desc") or "").strip()
            for node in self.source().iter()
        ]
        labels = [label for label in labels if label]
        if "Review" in labels and "Finished" in labels and "Grade" in labels:
            match = GRADE.search(labels[labels.index("Grade") + 1])
            if match:
                return tuple(Decimal(value.replace(",", ".")) for value in match.groups())
        for node in reversed(list(self.source().iter())):
            labels = [
                (child.get("text") or child.get("content-desc") or "").strip()
                for child in node.iter()
            ]
            if "Finished" not in labels:
                continue
            # A score may be exposed as one label or split across adjacent nodes.
            joined = " ".join(label for label in labels if label)
            scores = set(GRADE.findall(joined))
            if len(scores) == 1 and not re.search(r"highest grade|overall grade", joined, re.I):
                score, maximum = scores.pop()
                return Decimal(score.replace(",", ".")), Decimal(maximum.replace(",", "."))
        return None


def test_e2e_01_complete_quiz_successfully(record_property):
    settings = configuration()
    quiz = settings["MOODLE_QUIZ"]
    quiz_label = f"{quiz}, Quiz"
    evidence = PROJECT / "reports" / "generated" / f"e2e-01-{datetime.now():%Y%m%d-%H%M%S-%f}"
    evidence.mkdir(parents=True)

    options = UiAutomator2Options().load_capabilities({
        "platformName": "Android",
        "appium:automationName": "UiAutomator2",
        "appium:udid": settings["ANDROID_UDID"],
        "appium:appPackage": "com.moodle.moodlemobile",
        "appium:appActivity": ".MainActivity",
        "appium:noReset": True,
    })
    driver = webdriver.Remote(settings["APPIUM_SERVER_URL"], options=options)
    app = MoodleApp(driver, evidence)
    try:
        verify_only = os.environ.get("MOODLE_VERIFY_SUBMITTED_E2E") == "1"
        if verify_only:
            record_property("run_mode", "verify-already-submitted-attempt")
            app.find("Review")
        elif os.environ.get("MOODLE_RESUME_E2E") == "1":
            # Recovery after a locator failure before submission. The normal
            # entry point still requires authentication and a fresh attempt.
            record_property("run_mode", "resume-existing-unsubmitted-attempt")
            app.find(quiz)
            app.find(QUIZ["questions"][0]["question"])
        else:
            app.login(settings)
            app.tap(f"Course name {settings['MOODLE_COURSE']}", settings["MOODLE_COURSE"], scroll=True)
            app.find(quiz_label, quiz, scroll=True)
            app.completion_marker(quiz, "To do")
            app.screenshot("01-before-todo")

            app.tap(quiz_label, quiz)
            app.find("Attempt quiz now")
            existing = {"finished", "in progress", "continue attempt", "re-attempt quiz"}
            labels = {
                (node.get("text") or node.get("content-desc") or "").strip().casefold()
                for node in app.source().iter()
            }
            assert not existing.intersection(labels), "Quiz already has an attempt"
            app.tap("Attempt quiz now")
            try:
                app.find("Start attempt", timeout=3, click_ready=True).click()
            except TimeoutException:
                pass

        if not verify_only:
            app.answer_questions()
            app.tap("Submit", "Finish attempt...", "Finish attempt", scroll=True)
            app.find("Submit all and finish", scroll=True)
            app.screenshot("02-summary")
            app.tap("Submit all and finish")
            app.tap("SUBMIT", "Submit all and finish")

        # Some builds open the review after submission. Return to the quiz
        # attempt list through the review's own Finish review action.
        try:
            app.find("Finished", timeout=6)
        except TimeoutException:
            app.tap("Finish review", scroll=True)
        app.find(QUIZ["expected_attempt_state"])
        score, maximum = app.wait.until(
            lambda _: app.finished_attempt(), "No score found on the Finished attempt"
        )
        app.screenshot("03-finished-grade")
        assert (score, maximum) == (QUIZ["expected_grade"], QUIZ["maximum_grade"]), (
            f"Finished attempt scored {score}/{maximum}; expected 10/10"
        )

        driver.back()
        try:
            app.find(quiz_label, timeout=5)
        except TimeoutException:
            driver.back()
            app.find(quiz_label, scroll=True)
        app.completion_marker(quiz, "Done")
        app.screenshot("04-done")
    finally:
        driver.quit()
