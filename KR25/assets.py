from manim import *

################### CHARACTERS ##########################
def peep(body_color, head_color, prop, prop_scale, shape):
    # Create a filled triangle
    triangle = Triangle()
    triangle.set_fill(body_color, opacity=1)
    triangle.set_stroke(color=body_color, width=2)

    # Create a filled circle
    circle = Circle()
    circle.set_fill(head_color, opacity=1)
    circle.set_stroke(color=head_color, width=2)

    # Position the circle above the triangle
    circle.next_to(triangle, UP, buff=-0.5)

    # Load and scale the image
    image = ImageMobject(prop)
    image.scale(prop_scale)

    # Move the image to the center of the circle
    if shape == "carol":
        image.move_to(circle.get_center())
    elif shape == "bob":
        image.move_to(triangle.get_center()+ DOWN*0.17)
    elif shape == "alice":
        image.move_to(circle.get_center() + RIGHT*0.3)

    # Group the objects
    group = Group(triangle, circle, image)
    group.move_to(ORIGIN)
    return group

alice = peep(RED,RED,"carolhair.png",3.3,"alice")
bob = peep(GREEN,GREEN,"bobtie.png",1.3,"bob")
carol = peep(BLUE,BLUE,"reallycool.png",2,"carol")
def observer():
    body_color = GREY
    head_color = GREY
    # Create a filled triangle
    triangle = Triangle()
    triangle.set_fill(body_color, opacity=1)
    triangle.set_stroke(color=body_color, width=2)

    # Create a filled circle
    head = Square().scale(0.8)
    head.set_fill(head_color, opacity=1)
    head.set_stroke(color=head_color, width=2)

    # Position the circle above the triangle
    head.next_to(triangle, UP, buff=-0.5)

    # Load and scale the image
    image = ImageMobject("robo.png")
    image.scale(2)
    image.next_to(head, UP, buff=-0.5)
    image.shift(RIGHT*0.8)
    sc = 0.15
    eye1 = Circle(color=BLUE).scale(sc)
    eye1.set_fill(BLUE, opacity=1)
    eye2 = Circle(color=BLUE).scale(sc)
    eye2.set_fill(BLUE, opacity=1)
    nose = Triangle(color=WHITE).scale(sc)
    mouth = Rectangle(color=WHITE).scale(sc)
    mouth.set_fill(color=WHITE, opacity=1)


    # Move the image to the center of the circle
    eye1.move_to(head.get_center())
    eye2.move_to(head.get_center())
    eye1.shift(RIGHT*0.4)
    eye2.shift(LEFT*0.4)
    nose.move_to(head.get_center())
    nose.shift(DOWN*0.1)
    mouth.next_to(nose, DOWN, buff=0.2)

    # Group the objects
    group = Group(triangle, head, eye1, eye2, nose, mouth,image)
    group.move_to(ORIGIN)
    return group

class Alice(Group):
    def __init__(self):
        super().__init__()
        pass

class Bob(Group):
    def __init__(self):
        _head = Circle()
        _head.set_fill(BLUE, opacity=1)
        _head.move_to(ORIGIN)
        _body = Triangle()
        _body.set_fill(RED, opacity=1)
        _body.next_to(_head, DOWN, buff=0.1)

        super().__init__(_head, _body)
        #etc

class Carol(Group):
    def __init__(self):
        super().__init__()
        pass

class Observer(Group):
    def __init__(self):
        super().__init__()
        pass

###########################TEMPLATE TEXTS#################################
#Note: here are all text VGroups larger than one line - produced by lines factory method

def lines(prolog=None):
    if prolog:
        prolog_lines = prolog
    else:
        # Define Prolog lines with consistent MathTex formatting
        prolog_lines = [
            [r"\texttt{+(X,0,X).}"],
            [r"\texttt{+(X, s(Y), s(Z))}", r"\leftarrow", r"\texttt{+(X, Y, Z).}"]
        ]

    # Create a MathTex mobject for each line (with subparts for alignment and styling)
    line_mobjects = [MathTex(*parts, font_size=36) for parts in prolog_lines]
    return VGroup(*line_mobjects)

def lines_neg(prolog=None,color=WHITE):
    prolog_lines = []
    myTemplate = TexTemplate()
    myTemplate.add_to_preamble(r"\usepackage{amsmath}")
    if prolog:
        prolog_lines = prolog
    else:
        prolog_lines = [
            [r"\texttt{+(X,0,X).}"],
            [r"\texttt{+(X, s(Y), s(Z))}", r"\leftarrow", r"\texttt{+(X, Y, Z).}"]
        ]
    line_mobjects = [Tex(*parts, font_size=36,tex_template=myTemplate,color=color) for parts in prolog_lines]
    return VGroup(*line_mobjects)


nlp = lines([
    [r"\texttt{Supports(X, LeaderOf(X)).}"],
    [r"\texttt{Supports(X, Y)}", r"\leftarrow", r"\texttt{Mentions(X, Y).}"],
    [
        r"\texttt{Persuades(X, Y)}",
        r"\leftarrow",
        r"\texttt{Supports(X, Z), Supports(Y, Z), X}",
        r"\neq",
        r"\texttt{Y.}"
    ],
    [r"\texttt{Mentions(Y,Z)}", r"\leftarrow", r"\texttt{Persuades(X, Y), Supports(X, Z).}"]

])

social_contract = lines([
    [r"\dots \leftarrow \dots"] for i in range(10)
])
alice_interpretation = lines([
    [r"D",r"\texttt{ = \{alice, bob\}}"],
    [r"LeaderOf",r"\texttt{(alice) = bob}"],
    [r"LeaderOf", r"\texttt{(bob) = bob}"],
    [r"\texttt{Supports(alice,bob)."],
    [r"\texttt{Supports(bob,bob)."],
    [r"\texttt{Mentions(alice,bob)."],
    [r"\texttt{Persuades(alice,bob)."],
    [r"\texttt{Mentions(bob,bob)."]
])
alice_interpretation_neg = lines_neg([
    [r"D",r"\texttt{ = \{alice, bob\}}"],
    [r"LeaderOf",r"\texttt{(alice) = bob}"],
    [r"LeaderOf", r"\texttt{(bob) = bob}"],
    [r"\texttt{Supports(alice,bob)."],
    [r"\texttt{Supports(bob,bob)."],
    [r"\texttt{Mentions(alice,bob)."],
    [r"\texttt{Persuades(alice,bob)."],
    [r"\texttt{Mentions(bob,bob)."],
    [r"$\neg$\texttt{Supports(alice,alice)."],
    [r"$\neg$\texttt{Supports(bob,alice)."],
    [r"$\neg$\texttt{Mentions(alice,alice)."],
    [r"$\neg$\texttt{Mentions(bob,alice)."],
    [r"$\neg$\texttt{Persuades(bob,alice)."],
])


alice_interpretation_sub = [MathTex(*parts, font_size=36) for parts in [
    [r"D",r"\texttt{ = \{alice, bob\}}"],
    [r"LeaderOf",r"\texttt{(alice) = bob}"],
    [r"LeaderOf", r"\texttt{(bob) = bob}"],
    [r"\texttt{Supports(alice,bob)."],
    [r"\texttt{Supports(bob,bob)."],
    [r"\texttt{Mentions(alice,bob)."],
    [r"\texttt{Persuades(alice,bob)."],
    [r"\texttt{Mentions(bob,bob)."]
]]
bob_interpretation = lines([
    [r"D",r"\texttt{ = \{alice, bob\}}"],
    [r"LeaderOf",r"\texttt{(alice) = bob}"],
    [r"LeaderOf", r"\texttt{(bob) = bob}"],
    [r"\texttt{Supports(bob,bob)."],
    [r"\texttt{Mentions(alice,bob)."],
    [r"\texttt{Mentions(bob,bob)."]
])

carol_interpretation = lines([
    [r"D", r"\texttt{ = \{alice, bob, carol\}}"],
    [r"LeaderOf", r"\texttt{(alice) = alice}"],
    [r"LeaderOf", r"\texttt{(bob) = alice}"],
    [r"LeaderOf", r"\texttt{(carol) = carol}"],
    [r"\texttt{Supports(alice, alice)."],
    [r"\texttt{Supports(bob, alice)."],
    [r"\texttt{Supports(bob, bob)."],
    [r"\texttt{Supports(carol, carol)."],
    [r"\texttt{Mentions(bob, bob)."],
    [r"\texttt{Mentions(alice,alice)."],
    [r"\texttt{Mentions(carol, carol)."]
])

carol_interpretation_neg = lines_neg([
    [r"D", r"\texttt{ = \{alice, bob, carol\}}"],
    [r"LeaderOf", r"\texttt{(alice) = alice}"],
    [r"LeaderOf", r"\texttt{(bob) = alice}"],
    [r"LeaderOf", r"\texttt{(carol) = carol}"],
    [r"\texttt{Supports(alice, alice)."],
    [r"\texttt{Supports(bob, alice)."],
    [r"\texttt{Supports(bob, bob)."],
    [r"\texttt{Supports(carol, carol)."],
    [r"\texttt{Mentions(bob, bob)."],
    [r"\texttt{Mentions(alice,alice)."],
    [r"\texttt{Mentions(carol, carol)."],
    [r"$\neg$\texttt{Supports(alice,carol)."],
])
carol_interpretation_neg2 = lines_neg([
    [r"$\neg$\texttt{Supports(alice,bob)."],
    [r"$\neg$\texttt{Supports(bob,carol)."],
    [r"$\neg$\texttt{Supports(carol,alice)."],
    [r"$\neg$\texttt{Supports(carol,bob)."],
    [r"$\neg$\texttt{Mentions(alice,bob)."],
    [r"$\neg$\texttt{Mentions(alice,carol)."],
    [r"$\neg$\texttt{Mentions(bob,alice)."],
    [r"$\neg$\texttt{Mentions(bob,carol)."],
    [r"$\neg$\texttt{Mentions(carol,alice)."],
    [r"$\neg$\texttt{Mentions(carol,bob)."],
    [r"$\neg$\texttt{Persuades(alice,bob)."],
    [r"$\neg$\texttt{Persuades(alice,carol)."],
    [r"$\neg$\texttt{Persuades(bob,alice)."],
    [r"$\neg$\texttt{Persuades(bob,carol)."],
    [r"$\neg$\texttt{Persuades(carol,bob)."],
    [r"$\neg$\texttt{Persuades(carol,alice)."],], RED)

mystery_interpretation = lines([
    [r"D = \mathbb{N}"],
    [r"s(n) = \{ (n,m) | m = s(n)\}"],
    [r"\texttt{(1,0,1)}"],
    [r"\texttt{(1,1,2)}"],
    [r"\vdots"],

])
class AliceInterpretation(VGroup):
    def __init__(self):
        '''
        VGroup of MathTex representing Alice's Interpretation
        '''
        super().__init__()
        pass

class BobInterpretation(VGroup):
    def __init__(self):
        '''
        VGroup of MathTex representing Bob's Interpretation
        '''
        super().__init__()
        pass

class NLP(VGroup):
    def __init__(self):
        '''
        VGroup of MathTex representing the Normal Logic Program (Positive Program)
        '''
        super().__init__()
        pass

 # Optional: color the left arrows
    # for line in line_mobjects:
    #     for i, part in enumerate(line):
    #         if r"\leftarrow" in part.tex_string:
    #             part.set_color(YELLOW)

    # Group and arrange lines
    # program_group = VGroup(*line_mobjects).arrange(DOWN, aligned_edge=LEFT, buff=0.3)
    # program_group.move_to(ORIGIN)

    # Draw surrounding rectangle
    #rect = SurroundingRectangle(program_group, color=WHITE, buff=0.3)
    #line_mobjects.append(rect)