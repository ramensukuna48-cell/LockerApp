# main.py — локер для Android/desktop на Kivy

from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.core.window import Window
from kivy.utils import platform
from kivy.clock import Clock
from kivy.metrics import dp, sp

SECRET_CODE = "1111"


class LockerRoot(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.orientation = "vertical"
        self.padding = dp(32)
        self.spacing = dp(16)
        self.size_hint = (1, 1)

        Window.clearcolor = (0.12, 0.12, 0.12, 1)

        title = Label(
            text="[b]Система заблокирована[/b]",
            markup=True,
            font_size=sp(28),
            color=(0.83, 0.18, 0.18, 1),
            size_hint=(1, None),
            height=dp(60),
        )
        self.add_widget(title)

        self.add_widget(Label(
            text="За кодом писать сюда @l_home_l",
            font_size=sp(16),
            color=(1, 1, 1, 1),
            size_hint=(1, None),
            height=dp(40),
        ))

        self.code_input = TextInput(
            password=True,
            multiline=False,
            font_size=sp(24),
            halign="center",
            size_hint=(1, None),
            height=dp(64),
            background_color=(0.17, 0.17, 0.17, 1),
            foreground_color=(1, 1, 1, 1),
            cursor_color=(1, 1, 1, 1),
            input_type="number",
            input_filter=None,
        )
        self.code_input.bind(on_text_validate=self._on_unlock)
        self.add_widget(self.code_input)

        self.unlock_btn = Button(
            text="Разблокировать",
            font_size=sp(18),
            size_hint=(1, None),
            height=dp(56),
            background_color=(0.83, 0.18, 0.18, 1),
            background_normal="",
            color=(1, 1, 1, 1),
        )
        self.unlock_btn.bind(on_release=self._on_unlock)
        self.add_widget(self.unlock_btn)

        self.error_label = Label(
            text="",
            font_size=sp(14),
            color=(1, 0.32, 0.32, 1),
            size_hint=(1, None),
            height=dp(30),
        )
        self.add_widget(self.error_label)

        try:
            Window.fullscreen = "auto"
        except Exception:
            pass

        if platform == "android":
            Window.bind(on_keyboard=self._on_key)
            Clock.schedule_once(self._apply_android_flags, 0.5)

        Clock.schedule_once(self._focus_input, 0.3)

    def _focus_input(self, dt):
        try:
            self.code_input.focus = True
        except Exception:
            pass

    def _on_key(self, window, key, scancode, codepoint, modifier):
        if key == 27:
            return True
        return False

    def _apply_android_flags(self, dt):
        if platform != "android":
            return
        try:
            from jnius import autoclass
            PythonActivity = autoclass("org.kivy.android.PythonActivity")
            activity = PythonActivity.mActivity
            window = activity.getWindow()

            LayoutParams = autoclass("android.view.WindowManager$LayoutParams")
            FLAG_KEEP_SCREEN_ON = 128
            FLAG_SHOW_WHEN_LOCKED = 524288
            FLAG_TURN_SCREEN_ON = 2097152
            window.addFlags(
                FLAG_KEEP_SCREEN_ON | FLAG_SHOW_WHEN_LOCKED | FLAG_TURN_SCREEN_ON
            )

            decor = window.getDecorView()
            SYSTEM_UI_FLAG_IMMERSIVE_STICKY = 0x00001000
            SYSTEM_UI_FLAG_LAYOUT_STABLE = 0x00000100
            SYSTEM_UI_FLAG_LAYOUT_HIDE_NAVIGATION = 0x00000200
            SYSTEM_UI_FLAG_LAYOUT_FULLSCREEN = 0x00000400
            SYSTEM_UI_FLAG_HIDE_NAVIGATION = 0x00000002
            SYSTEM_UI_FLAG_FULLSCREEN = 0x00000004
            decor.setSystemUiVisibility(
                SYSTEM_UI_FLAG_IMMERSIVE_STICKY
                | SYSTEM_UI_FLAG_LAYOUT_STABLE
                | SYSTEM_UI_FLAG_LAYOUT_HIDE_NAVIGATION
                | SYSTEM_UI_FLAG_LAYOUT_FULLSCREEN
                | SYSTEM_UI_FLAG_HIDE_NAVIGATION
                | SYSTEM_UI_FLAG_FULLSCREEN
            )
        except Exception as e:
            print("android flags error:", e)

    def _on_unlock(self, instance):
        entered = self.code_input.text.strip()
        if entered == SECRET_CODE:
            App.get_running_app().stop()
        else:
            self.error_label.text = "Неверный код. Попробуйте снова."
            self.code_input.text = ""
            self.code_input.focus = True


class LockerApp(App):
    def build(self):
        self.title = "Locker"
        return LockerRoot()


if __name__ == "__main__":
    LockerApp().run()
