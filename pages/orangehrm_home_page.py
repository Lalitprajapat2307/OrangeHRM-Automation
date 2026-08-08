from playwright.sync_api import Page


class HomePage:

    def __init__(self, page: Page):
        self.page = page
        self.upgrade_button = page.get_by_role("button", name="Upgrade")
        self.performance_menu = page.get_by_role("link", name="Performance")
        self.dashboard_menu = page.get_by_role("link", name="Dashboard")

    def is_upgrade_button_visible(self):
        return self.upgrade_button.is_visible()

    def click_performance(self):
        self.performance_menu.click()

    def click_dashboard(self):
        self.dashboard_menu.click()