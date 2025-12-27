class circle():
    def __init__(self, l, w):
        self.length = l
        self.width = w
    def circle_area(self):
        return self.length*self.width
newCircle = circle(15,10)
print("Dimension of Circle - Length : %d width : %d" % (newCircle.length, newCircle.width))
print("Area of Circle :", newCircle.circle_area())