
class Text:
    def __init__(self, text, font, color, x, y, center=False, topright=False):
        self.text = text
        self.font = font
        self.color = color 
        self.x = x
        self.y = y
        self.center = center
        self.topright = topright

    def draw(self, surface):
        rendered = self.font.render(self.text, True, self.color)
        rect = rendered.get_rect()

        if self.center:
            rect.center = (self.x, self.y)
        elif self.topright:
            rect.topright = (self.x, self.y)
        else:
            rect.topleft = (self.x, self.y)

        surface.blit(rendered, rect)

    def update_text(self, new_text):
        self.text = new_text