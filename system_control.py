import screen_brightness_control as sbc

class SystemControl:

    def brightness_up(self):

        current = sbc.get_brightness()[0]
        sbc.set_brightness(min(100, current + 10))

    def brightness_down(self):

        current = sbc.get_brightness()[0]
        sbc.set_brightness(max(0, current - 10))