
from manim import *

class VideoScene(Scene):
    def construct(self):
        title = Text("Error Generating Scene", color=RED)
        details = Text("Please check the logs.", font_size=24).next_to(title, DOWN)
        self.add(title, details)
        self.wait(2)
