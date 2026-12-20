def test_homepage_loads(driver, app_url):
    driver.get(app_url)
    print("Page title:", driver.title)
    assert "Task Manager" in driver.title
    assert driver.find_element("tag name", "h1").text == "Task Manager"
