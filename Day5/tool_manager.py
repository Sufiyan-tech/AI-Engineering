from tools import (generate_password, get_current_time, roll_dice)


def execute_tool(user_input):
    text = user_input.lower()
    if "time" in text or "clock" in text:
        return get_current_time()
    elif "password" in text or "passcode" in text:
        return generate_password()
    elif "dice" in text or "die" in text:
        return roll_dice()

    return None    