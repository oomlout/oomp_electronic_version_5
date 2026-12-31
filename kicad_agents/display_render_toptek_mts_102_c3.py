"""Toptek MTS-102-C3 drawing-based display recipe."""
from kicad_agents import display_model_toptek_mts_102_c3 as model
from kicad_agents import display_drawing_studio as studio

PART = model.PART


def recipe():
    return studio.recipe(model)


if __name__ == "__main__":
    studio.main(model, __file__)
