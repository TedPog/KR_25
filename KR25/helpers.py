from manim import *

def highlight_text3(program, target_string, color=YELLOW):
    """
    Highlights all instances of target_string in a program representation.

    Args:
        program (VGroup or list of MathTex): The visual representation of the Prolog program.
        target_string (str): The string to highlight.
        color (Color): The color to use for highlighting.
    """
    for line in program:
        # line is a MathTex object (possibly with multiple submobjects)
        for part in line:
            if target_string in part.tex_string:
                print(f"target: {target_string}, part: {part.tex_string}")
                # Highlight only the matching substring(s)
                try:
                    #part = MathTex(part.tex_string, substrings_to_isolate=target_string)
                    part.set_color_by_tex(tex=target_string, color=color)
                except Exception as e:
                    print(f"Warning: Failed to highlight in part '{part.tex_string}': {e}")
    return program
def highlight_text2(program, target_string, color=YELLOW):
    """
    Highlights all instances of target_string in the given MathTex program.

    Args:
        program (VGroup or list of MathTex): The visual representation of the Prolog program.
        target_string (str): The LaTeX string to highlight (must match exactly).
        color (Color): The highlight color.
    """
    for line in program:
        if isinstance(line, MathTex):
            try:
                line.set_color_by_tex(target_string, color)
            except Exception as e:
                print(f"Warning: Failed to highlight '{target_string}' in '{line.tex_string}': {e}")

def highlight_lines(lines,indices, color=YELLOW):
    for index in indices:
        lines[index].set_color(color)

def highlight_text(program, target_string, color=YELLOW):
    """
    Replaces each MathTex in the program with a new one that isolates and highlights the target substring.

    Args:
        program (VGroup or list of MathTex): The visual representation of the Prolog program.
        target_string (str): The LaTeX substring to highlight (must match exactly).
        color (Color): The highlight color to apply.
    """
    for i, line in enumerate(program):
        if isinstance(line, MathTex):
            # Recreate the MathTex line with substring isolation
            new_line = MathTex(
                line.tex_string,
                font_size=line.font_size,
                substrings_to_isolate=[target_string]
            )
            new_line.set_color_by_tex(target_string, color)

            # Replace the original line in the group
            program[i] = new_line

