"""Existing renderer entry point for the shared studio helper."""
from helper._framework.discovery import registry


def studio_for_recipe(studio, recipe):
    return registry().require("render/studio").run(studio=studio, recipe=recipe)
