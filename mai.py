from kivy.app import App
from kivy.clock import Clock

class AimWH(App):
    def build(self):
        Clock.schedule_once(lambda dt: self.stop(), 0.2)
        return None

AimWH().run()
