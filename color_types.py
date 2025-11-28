def to_byte(func):
    def byter(*args):
        return Byte(func(*args))
    return byter


class Byte(int):
    def __new__(cls, x: int):
        while x not in range(0, 256):
            if x > 128: x -= 1
            else: x += 1

        return super().__new__(cls, x)

    @to_byte
    def __add__(self, value):
        return super().__add__(value)

    @to_byte
    def __sub__(self, value):
        return super().__sub__(value)
    
    @to_byte
    def __mul__(self, value):
        return super().__mul__(value)
    
    @to_byte
    def __truediv__(self, value):
        return super().__truediv__(value)
    
    @to_byte
    def __divmod__(self, value):
        return super().__divmod__(value)


class Color:
    def __init__(self, red: Byte, green: Byte, blue: Byte):
        self.__red = Byte(red)
        self.__green = Byte(green)
        self.__blue = Byte(blue)

    def __add__(self, other: Color) -> Color:
        oth_r, oth_g, oth_b = other.get()
        res_red = (int(oth_r) + self.__red) // 2
        res_green = (int(oth_g) + self.__green) // 2
        res_blue = (int(oth_b) + self.__blue) // 2
        return Color(res_red, res_green, res_blue)

    def inverse(self) -> Color:
        inverse = lambda byte: byte + (128 - byte) * 2
        return Color\
        (
            inverse(self.__red),
            inverse(self.__green),
            inverse(self.__blue)
        )

    def get(self) -> tuple[Byte, Byte, Byte]:
        return self.__red, self.__green, self.__blue
    
    @staticmethod
    def by_hex_code(hex_code: str) -> Color:
        hex_code = (hex_code[1:3], hex_code[3:5], hex_code[5:])
        red = int(hex_code[0], base=16)
        green = int(hex_code[1], base=16)
        blue = int(hex_code[2], base=16)
        return Color(red, green, blue)
    
    def __str__(self) -> str:
        dbl = lambda string: f'0{string}' if len(string) == 1 else string
        color = f'#{dbl(hex(self.__red)[2:])}{dbl(hex(self.__green)[2:])}{dbl(hex(self.__blue)[2:])}'
        return color

    def __repr__(self) -> str:
        return self.__str__()
