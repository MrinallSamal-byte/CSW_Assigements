class Image:
    def __init__(self, width=0, height=0, color=""):
        self.imageWidth = width
        self.imageHeight = height
        self.colorCode = color
    
    def set_width(self, width):
        self.imageWidth = width
    
    def set_height(self, height):
        self.imageHeight = height
    
    def set_color(self, color):
        self.colorCode = color
    
    def get_width(self):
        return self.imageWidth
    
    def get_height(self):
        return self.imageHeight
    
    def get_color(self):
        return self.colorCode
    
    def __str__(self):
        return f"Image: {self.imageWidth}x{self.imageHeight}, Color: {self.colorCode}"

img1 = Image()
img2 = Image(1920, 1080, "RGB")
print(img1)
print(img2)
