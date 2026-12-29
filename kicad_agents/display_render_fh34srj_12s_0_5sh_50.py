"""Exact drawing-based studio entry point."""
from kicad_agents import display_model_fh34srj_12s_0_5sh_50 as model
from kicad_agents import display_package_studio as studio

PART = model.PART


def recipe():
    return studio.recipe(model)


if __name__ == "__main__":
    studio.main(model, __file__)
