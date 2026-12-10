
class Colour:

    def __init__(self, r, g, b):

    
        self._red = 0
        self._green = 0
        self._blue = 0

        if r < 256 and r >= 0:
            self._red = r
        if g < 256 and g >= 0:
            self._green = g
        if b < 256 and b >= 0:
            self._blue = b

    def __str__(self):
        return f'({self._red}, {self._green}, {self._blue})'

    def __repr__(self): #repr wants attribute name=val 
        return f'Colour(red={self._red}, green={self._green}, blue={self._blue})'

    def __add__(self, other):
        new_red = self._red + other.red()
        new_green = self._green + other.green()
        new_blue = self._blue + other.blue()
        
        return Colour(new_red, new_green, new_blue)

    def __sub__(self, other):
        new_red = self._red - other.red()
        new_green = self._green - other.green()
        new_blue = self._blue - other.blue()
        
        return Colour(new_red, new_green, new_blue)
        

    def __eq__(self, other):
        return self._red == other.red() and self._blue == other.blue() and \
                           self._green == other.green()

    def __lt__(self, other): #filling out lt also fills out gt
        return self._red < other.red() and self._green < other.green() and \
               self._blue < other.blue()

    def __le__(self, other): #ADDED FUNCTION, NOT ASKED FOR IN HW
        return self._red <= other.red() and self._green <= other.green() and \
               self._blue <= other.blue()



    def hex(self):
        fill = '0'
        s = f'#{self._red:{fill}2x}{self._green:{fill}2x}{self._blue:{fill}2x}'
        return s.upper()

    def luminosity(self):

        max_v = max(self._red, self._green, self._blue) / 255
        min_v = min(self._red, self._green, self._blue) / 255

        lum = 0.5 * (max_v + min_v)
        return lum

    def saturation(self):

        #If Luminance is less or equal to 0.5, then Saturation = (max-min)/(max+min)
        #If Luminance is bigger then 0.5. then Saturation = ( max-min)/(2.0-max-min)
        
        max_v = max(self._red, self._green, self._blue) / 255
        min_v = min(self._red, self._green, self._blue) / 255

        lum = self.luminosity()

        if max_v == min_v:
            sat = 0
        elif lum <= 0.5:
            sat = (max_v - min_v) / (max_v + min_v)
        else:
            sat = (max_v - min_v) / (2.0 - max_v - min_v)

        return sat

    def red(self):
        return self._red

    def green(self):
        return self._green

    def blue(self):
        return self._blue

 



            
