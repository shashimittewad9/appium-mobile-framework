"""Touch gestures through W3C actions, so they work on Android and iOS alike."""

from selenium.webdriver.common.actions import interaction
from selenium.webdriver.common.actions.action_builder import ActionBuilder
from selenium.webdriver.common.actions.pointer_input import PointerInput


def swipe(driver, start: tuple[int, int], end: tuple[int, int], duration_ms: int = 600):
    finger = PointerInput(interaction.POINTER_TOUCH, "finger")
    actions = ActionBuilder(driver, mouse=finger)
    actions.pointer_action.move_to_location(*start)
    actions.pointer_action.pointer_down()
    actions.pointer_action.pause(duration_ms / 1000)
    actions.pointer_action.move_to_location(*end)
    actions.pointer_action.release()
    actions.perform()


def scroll_down(driver):
    size = driver.get_window_size()
    x = size["width"] // 2
    swipe(driver, (x, int(size["height"] * 0.75)), (x, int(size["height"] * 0.25)))
