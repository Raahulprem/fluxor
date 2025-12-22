def close_other_tabs(driver):
    # Get the handle of the current tab (first tab you want to keep)
    first_tab = driver.current_window_handle

    # Get all window handles (all open tabs)
    all_tabs = driver.window_handles

    # Close all tabs except the first one
    for tab in all_tabs:
        if tab != first_tab:
            driver.switch_to.window(tab)
            driver.close()

    # Switch back to the first tab
    driver.switch_to.window(first_tab)
    