from manim import *

class BouncingGroupScene(Scene):
    def construct(self):
        # Create a filled triangle
        triangle = Triangle()
        triangle.set_fill(BLUE, opacity=1)
        triangle.set_stroke(color=WHITE, width=2)

        # Create a filled circle
        circle = Circle()
        circle.set_fill(RED, opacity=1)
        circle.set_stroke(color=WHITE, width=2)

        # Position the circle above the triangle
        circle.next_to(triangle, UP, buff=0.2)

        # Load and scale the image
        image = ImageMobject("reallycool.png")
        image.scale(2)

        # Move the image to the center of the circle
        image.move_to(circle.get_center())

        # Group the objects
        group = Group(triangle, circle, image)
        group.move_to(ORIGIN)

        # Add to scene
        self.add(group)

        # Define bounce heights and durations
        bounces = [
            (0.5, 0.4),
            (-0.4, 0.3),
            (0.3, 0.25),
            (-0.2, 0.2),
            (0.1, 0.15),
            (-0.05, 0.1),
        ]

        # Animate the bounce sequence
        for height, duration in bounces:
            self.play(group.animate.shift(UP * height), run_time=duration)

        self.wait()
