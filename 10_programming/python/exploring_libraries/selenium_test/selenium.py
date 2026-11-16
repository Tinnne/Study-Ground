import marimo

__generated_with = "0.25.2"
app = marimo.App()


@app.cell
def _():
    import time

    from selenium import webdriver
    from selenium.webdriver.common.by import By
    from selenium.webdriver.common.keys import Keys

    return By, Keys, time, webdriver


@app.cell
def _():
    account = "johndoe12337"
    password = "scrapingaccount123"
    return


@app.cell
def _(webdriver):
    driver = webdriver.Chrome()
    url = "https://apple.com"
    driver.get(url)
    return (driver,)


@app.cell
def _(By, driver):
    search = driver.find_element(By.ID, "globalnav-menubutton-link-search")
    return (search,)


@app.cell
def _(driver):
    driver.page_source
    return


@app.cell
def _(Keys, search, time):
    search.click()
    time.sleep(1)
    search.send_keys("Pro")
    search.send_keys(Keys.RETURN)
    return


@app.cell
def _(driver):
    driver.quit()
    return


if __name__ == "__main__":
    app.run()
