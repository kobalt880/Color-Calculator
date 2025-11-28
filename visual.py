from tkinter import *
from tkinter import colorchooser
from color_types import *


class ColoredButton(Button):
    default_color = (255, 255, 255)

    def __init__(self, color: Color, *args, **kwargs):
        self.__color = color
        self.__update_visual_color = lambda:\
        self.configure(bg=str(self.__color), fg=str(self.__color.inverse()))
    
        super().__init__(*args, bg=str(self.__color), **kwargs)

    def set_color(self, new: Color):
        if isinstance(new, Color):
            self.__color = new
            self.__update_visual_color()
        else:
            raise ValueError('Invalid color type')
        
    def drop_color(self):
        self.set_color(Color(*ColoredButton.default_color))

    def get_color(self) -> Color:
        return self.__color
    

class ColorCalculator(Frame):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.__first_colbut = None
        self.__second_colbut = None
        self.__frame_pack_args = dict(expand=True, ipadx=50, ipady=40, padx=10)
        self.__create_widgets()
        self.__place_widgets()

    def __create_widgets(self):
        self.__expression = Frame(self)

        set_first_command = lambda:\
            self.__first_colbut.configure(command=self.select_color(self.__first_colbut))
        set_second_command = lambda:\
            self.__second_colbut.configure(command=self.select_color(self.__second_colbut))

        self.__first_colbut = ColoredButton(Color(*ColoredButton.default_color), self.__expression, text='Col 1')
        self.__second_colbut = ColoredButton(Color(*ColoredButton.default_color), self.__expression, text='Col 2')
        set_first_command()
        set_second_command()

        self.__result_colbut = ColoredButton(
            Color(255, 255, 255), self.__expression, text='Col 3', command=self.drop_color
        )
        self.__plus = Label(self.__expression, text='+')
        self.__equals = Button(self.__expression, text=' = ', command=self.calculate)
        self.__invert_button = Button(self, text='Invert all', command=self.invert_all)

    def __place_widgets(self):
        expression_pack_args = dict(expand=True, side=LEFT, anchor=S)
        external_pack_agrs = dict(expand=True)

        self.__first_colbut.pack(**expression_pack_args)
        self.__plus.pack(**expression_pack_args)
        self.__second_colbut.pack(**expression_pack_args)
        self.__equals.pack(**expression_pack_args)
        self.__result_colbut.pack(**expression_pack_args)

        self.__expression.pack(**external_pack_agrs, fill=BOTH)
        self.__invert_button.pack(**external_pack_agrs)

    def select_color(self, chagable_colbut: ColoredButton):
        def color_selection():
            hex_color = colorchooser.askcolor(initialcolor=str(chagable_colbut.get_color()))
            
            if hex_color != (None, None):
                new_color = Color(*hex_color[0])
                chagable_colbut.set_color(new_color)

        return color_selection
    
    def drop_color(self):
        self.__first_colbut.drop_color()
        self.__second_colbut.drop_color()
        self.__result_colbut.drop_color()

    def calculate(self):
        color1 = self.__first_colbut.get_color()
        color2 = self.__second_colbut.get_color()
        self.__result_colbut.set_color(color1 + color2)
    
    def invert_all(self):
        new_first_col = self.__first_colbut.get_color().inverse()
        new_second_col = self.__second_colbut.get_color().inverse()
        new_result_col = self.__result_colbut.get_color().inverse()

        self.__first_colbut.set_color(new_first_col)
        self.__second_colbut.set_color(new_second_col)
        self.__result_colbut.set_color(new_result_col)

    def pack(self, *args, **kwargs):
        super().pack(*args, **self.__frame_pack_args, **kwargs)


class Application(Tk):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.resizable(False, False)
        self.title('Color Calculator')
        self.__init_main_frame()
    
    def __init_main_frame(self):
        main_frame = ColorCalculator(self)
        main_frame.pack()
    
    def run(self):
        self.mainloop()
