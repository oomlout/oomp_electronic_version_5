"""Molex Easy-On 200528-0150 drawing-based display recipe."""
from kicad_agents import display_model_molex_200528_0150 as model
from kicad_agents import display_drawing_studio as studio

PART = model.PART


def recipe():
    return studio.recipe(model)


if __name__ == "__main__":
    studio.main(model, __file__)
