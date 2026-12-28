"""Exact drawing-based studio entry point."""
from kicad_agents import display_model_gt_tc054
from kicad_agents import display_drawing_studio as studio

model = display_model_gt_tc054.order("a")
PART = model.PART


def recipe():
    return studio.recipe(model)


if __name__ == "__main__":
    studio.main(model, __file__)
