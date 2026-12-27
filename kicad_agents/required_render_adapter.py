"""Fail closed when a display recipe requires a particular package adapter.

The requirement pins the adapter source by digest and names the module so that
an ordinary renderer cannot silently replace a reviewed package-specific view.
This module validates provenance; it does not execute arbitrary recipe code.
"""
import re


def required_adapter(recipe):
    requirement = recipe.get('model', {}).get('required_adapter')
    if requirement is None:
        return None
    if not isinstance(requirement, dict) or set(requirement) != {'module', 'sha256'}:
        raise ValueError('Invalid required display adapter')
    module, digest = requirement['module'], requirement['sha256']
    if not isinstance(module, str) or not re.fullmatch(r'display_render_[a-z0-9_]+', module):
        raise ValueError('Invalid display adapter module')
    if not isinstance(digest, str) or not re.fullmatch(r'[0-9a-f]{64}', digest):
        raise ValueError('Invalid display adapter digest')
    return module, digest


def adapter_provenance_valid(recipe, manifest, source_available):
    try:
        requirement = required_adapter(recipe)
        if requirement is None:
            return True
        module, digest = requirement
        return (manifest.get('model', {}).get('adapter_sha256') == digest
                and source_available(digest, 'kicad_agents/' + module + '.py'))
    except (ValueError, AttributeError, TypeError):
        return False
