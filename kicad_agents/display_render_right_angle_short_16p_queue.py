"""Audited 16-position short-tail right-angle header candidate."""
from kicad_agents.display_render_right_angle_short_family import part_id, prepare_for, stage
PART = part_id(16)
def prepare(recipes): return prepare_for(16, recipes)
if __name__ == '__main__':
    stage(16)
    print('Staged', PART)
