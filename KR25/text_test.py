from manim import *

class TwoLineColoredMathScene(Scene):
    def construct(self):
        # Create each line separately so we can color them individually
        top_line = MathTex(r"u \leftarrow i love ", font_size=72).set_color(PURPLE)
        bottom_line = MathTex(r"B) \leftarrow :3", font_size=72).set_color(GREEN)

        # Stack them vertically with a small buffer
        lines = VGroup(top_line, bottom_line).arrange(DOWN, buff=0.5)
        lines.move_to(ORIGIN)

        # Add to scene
        self.add(lines)
        self.wait(2)
