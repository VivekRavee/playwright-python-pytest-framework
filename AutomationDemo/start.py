from playwright.sync_api import sync_playwright,expect

with sync_playwright() as p:
    browser = p.chromium.launch(headless = True)
    context = browser.new_context(record_video_dir="videos/")
    context.tracing.start(screenshots=True,snapshots=True, sources=True)
    page = context.new_page()
    page.goto("https://testing.qaautomationlabs.com/")
    page.locator("//i[@class='nav-icon fas fa-window-restore']").click()
    

    
    frame = page.frame_locator("iframe[name='iframe1']")
    frame.get_by_title("Click me in iframe 1").click()
    page.screenshot(path="fullpage.png")
    frame2= page.frame_locator("iframe[name='iframe2']")
    frame2.get_by_title("Click me in iframe 2").click()
    page.screenshot(path="fullpage1.png")

    page.locator("//i[@class='nav-icon fas fa-hand-rock']").click()
    item1 = page.get_by_test_id("dnd-item-1")
    item2 = page.get_by_test_id("dnd-item-2")
    item1.drag_to(item2)
    page.wait_for_timeout(3000)
    page.screenshot(path="drag.png")
    item1.hover()
    page.mouse.down()
    item2.hover()
    page.mouse.up()
    page.screenshot(path="drag2.png")

    """
    page .goto("https://shop.qaautomationlabs.com/")
    page.get_by_placeholder("Email").fill("demo@demo.com")
    page.get_by_placeholder("Password").fill("demo")
    page.get_by_role("button",name="Login").click()
    #print(page.get_by_test_id("header-logo").get_attribute("alt"))
    assert page.get_by_test_id("header-logo").get_attribute("alt") == "QA Automation Labs"
    page.screenshot(path="Home.png")
    page.get_by_title("Shop Women Fashion").click()
    page.wait_for_load_state(state="networkidle",timeout=10000)
    page.screenshot(path="Home.png",full_page=True)
    page.get_by_title("Sort products").select_option("Price: High to Low")
    page.screenshot(path="Home1.png",full_page=True)
    page.go_back()
    page.screenshot(path="Home2.png",full_page=True)
    page.go_forward()
    page.screenshot(path="Home3.png",full_page=True)"""

    context.tracing.stop(path="trace.zip")
    browser.close()

