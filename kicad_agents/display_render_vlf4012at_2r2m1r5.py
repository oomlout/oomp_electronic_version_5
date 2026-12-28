"""Exact drawing-based studio entry point."""
from kicad_agents import display_model_vlf4012at_2r2m1r5 as model
from kicad_agents import display_drawing_studio as studio

PART = model.PART


def recipe():
    return studio.recipe(model)


if __name__ == "__main__":
    studio.main(model, __file__)
