import kivy
from kivy.app import App
from kivy.config import Config
from kivy.uix.label import Label
from kivy.uix.gridlayout import GridLayout
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.uix.widget import Widget
from kivy.properties import ObjectProperty
from kivy.uix.floatlayout import FloatLayout
from kivy.core.window import Window
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.screenmanager import ScreenManager, Screen
from kivy.properties import NumericProperty
from kivy.lang import Builder
from kivy.uix.screenmanager import SlideTransition, SwapTransition, FadeTransition, \
                                   WipeTransition, NoTransition, CardTransition, FallOutTransition, RiseInTransition
from kivy.animation import Animation
from kivy.properties import StringProperty
from kivy.graphics import Color, RoundedRectangle
from kivy.properties import ListProperty


Builder.load_file('myapp.kv')


class MainScreen(Screen):
    pass

class FirstScreen(Screen):
    protein = NumericProperty(0)
    starch = NumericProperty(0)
    fat = NumericProperty(0)
    weight = NumericProperty(0)

    wprotein = NumericProperty(0)
    wstarch = NumericProperty(0)
    wfat = NumericProperty(0)
    calories = NumericProperty(0)

    def make_bgy(self):
        self.wprotein = self.weight * self.protein
        self.wstarch = self.weight * self.starch
        self.wfat = self.weight * self.fat
        self.calories = (self.wprotein + self.wstarch) * 4 + (self.wfat * 9)
        print(self.protein)
        print(self.starch)
        print(self.fat)
        print(self.weight)
        print(self.wprotein)
        print(self.wstarch)
        print(self.wfat)
        print(self.calories)
        print('good')

        self.show_results()

    def show_results(self):
        results_screen = self.manager.get_screen('first_two')

        # Передаем значения
        results_screen.wprotein = self.wprotein
        results_screen.wstarch = self.wstarch
        results_screen.wfat = self.wfat
        results_screen.calories = self.calories

        # Переключаем экран
        self.manager.current = 'first_two'

class First_TwoScreen(Screen):
    wprotein = NumericProperty(0)
    wstarch = NumericProperty(0)
    wfat = NumericProperty(0)
    calories = NumericProperty(0)

class SecondScreen(Screen):
    weight_water = NumericProperty(0)
    water_two = NumericProperty(0)

    def make_water(self):
        water_two = self.weight_water * 0.03
        self.water_two = round(water_two, 2)
        self.water()

    def water(self):
        results_screen_two = self.manager.get_screen('second_two')

        results_screen_two.water_two = self.water_two

        self.manager.current = 'second_two'

class Second_TwoScreen(Screen):
    water_two = NumericProperty(0)

class ThirdScreen(Screen):
    pass

class Third_TwoScreen(Screen):
    pass

class MySheet(Widget):
    Window.size = (360, 480)  # размер окна
    # Window.fullscreen = 'auto'  # полноэкранный режим
    Window.minimum_width, Window.minimum_height = 300, 200  # Минимальный размер
    # print(Window.size)  # Проверка текущих размеров
    # print(Window.rotation)  # Проверка угла поворота

class MyApp(App):
    def build(self):
        sm = ScreenManager()
        sm.transition = NoTransition()
        sm.add_widget(MainScreen(name='main'))
        sm.add_widget(FirstScreen(name='first'))
        sm.add_widget(First_TwoScreen(name='first_two'))
        sm.add_widget(SecondScreen(name='second'))
        sm.add_widget(Second_TwoScreen(name='second_two'))
        sm.add_widget(ThirdScreen(name='third'))
        sm.add_widget(Third_TwoScreen(name='third_two'))
        return sm


if __name__ == "__main__":
    MyApp().run()

