_needs_reload = 'bpy' in locals()

import bpy

from . import preferences

if _needs_reload:
    import importlib
    importlib.reload(preferences)


def register():
    bpy.utils.register_class(preferences.BT_MT_config_menu)
    bpy.utils.register_class(preferences.SA_Preferences)


def unregister():
    bpy.utils.unregister_class(preferences.SA_Preferences)
    bpy.utils.unregister_class(preferences.BT_MT_config_menu)
