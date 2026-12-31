"""Exact drawing-based studio entry point."""
from kicad_agents import display_model_roving_networks_rn131g as model
from kicad_agents import display_drawing_studio as studio

PART = model.PART


def recipe():
    return studio.recipe(model)


if __name__ == "__main__":
    studio.main(model, __file__)

