"""Run in Unreal Python. List material instances under changed parents for recook review.
import runpy
audit = runpy.run_path('material_children.py')['audit']
print(audit(['/Game/Terrain/M_Ground'], '/Game/Terrain'))
Pass package paths without the dot suffix. No writes or automatic cooking.
"""

FLAGS = ('override_blend_mode', 'override_two_sided', 'override_shading_model',
         'override_opacity_mask_clip_value', 'override_dithered_lod_transition',
         'override_is_thin_surface', 'override_cast_dynamic_shadow_as_masked')


def affected(rows, changed):
    """Report descendants conservatively, including switches inherited from a parent."""
    changed = set(changed)
    if not changed:
        raise ValueError('Specify changed parent packages')
    for row in rows:
        parents = [name for name in row['chain'] if name in changed]
        if parents or row.get('unknown'):
            yield {'asset': row['asset'], 'parents': parents,
                   'inspect': row['flags'], 'unknown': row.get('unknown', [])}


def describe(item, ue):
    row = dict(asset=str(item.package_name), chain=[], flags=[], unknown=[])
    try:
        mesh = item.get_asset()
        parent = mesh.get_editor_property('parent')
        if not parent:
            row['unknown'].append('missing parent')
        while parent:
            name = parent.get_path_name().split('.')[0]
            if name in row['chain']:
                row['unknown'].append('parent cycle')
                break
            row['chain'].append(name)
            if not isinstance(parent, ue.MaterialInstance):
                break
            parent = parent.get_editor_property('parent')
        overrides = mesh.get_editor_property('base_property_overrides')
    except Exception as exc:
        row['unknown'].append(type(exc).__name__)
        return row
    for flag in FLAGS:
        try:
            if overrides.get_editor_property(flag):
                row['flags'].append(flag)
        except Exception:
            row['unknown'].append(flag)
    try:
        for switch in ue.MaterialEditingLibrary.get_static_switch_parameter_names(mesh):
            row['flags'].append('switch ' + str(switch))
    except Exception:
        row['unknown'].append('static switches')
    return row


def audit(changed, scope):
    """Use a narrow content folder. Asset loads can consume memory."""
    import unreal as ue
    if not scope.startswith('/Game/') or not scope.rstrip('/').startswith('/Game/'):
        raise ValueError('Supply a /Game/ subfolder')
    registry = ue.AssetRegistryHelpers.get_asset_registry()
    registry.search_all_assets(True)
    names = registry.get_assets_by_class(ue.TopLevelAssetPath('/Script/Engine', 'MaterialInstanceConstant'), True)
    rows = (describe(item, ue) for item in names if str(item.package_name).startswith(scope.rstrip('/') + '/'))
    return list(affected(rows, changed))
