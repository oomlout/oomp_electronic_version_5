"""Exact drawing-based studio entry point."""
from kicad_agents.display_model_abracon_abm3b import select
from kicad_agents import display_drawing_studio as studio

model = select("12.288")
PART = model.PART


def recipe():
    return studio.recipe(model)


if __name__ == "__main__":
    studio.main(model, __file__)
