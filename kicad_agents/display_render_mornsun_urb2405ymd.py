"""Exact listing-based studio entry point."""
from kicad_agents import display_model_mornsun_urb2405ymd as model
from kicad_agents import display_listing_studio as studio

PART = model.PART


def recipe():
    return studio.recipe(model)


if __name__ == "__main__":
    studio.main(model, __file__)
