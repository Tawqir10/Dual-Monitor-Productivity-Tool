from screeninfo import get_monitors


def get_second_monitor():
    for monitor in get_monitors():
        if monitor.is_primary == False:
            return monitor
    return None

second_monitor = get_second_monitor()
if second_monitor is None:
    print("No monitor found")
else:
    print(second_monitor)


