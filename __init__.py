# Copyright (C) 2023 Spencer Magnusson
# semagnum@gmail.com
# Created by Spencer Magnusson
#     This program is free software: you can redistribute it and/or modify
#     it under the terms of the GNU General Public License as published by
#     the Free Software Foundation, either version 3 of the License, or
#     (at your option) any later version.
#     This program is distributed in the hope that it will be useful,
#     but WITHOUT ANY WARRANTY; without even the implied warranty of
#     MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
#     GNU General Public License for more details.
#     You should have received a copy of the GNU General Public License
#     along with this program.  If not, see <http://www.gnu.org/licenses/>.

_needs_reload = 'bpy' in locals()

import bpy

from . import save_load, icon_gen, model, offline, operators, panels, preferences

if _needs_reload:
    import importlib
    importlib.reload(save_load)
    importlib.reload(icon_gen)
    importlib.reload(model)
    importlib.reload(offline)
    importlib.reload(operators)
    importlib.reload(panels)
    importlib.reload(preferences)


bl_info = {
    'name': 'BLint',
    'author': 'Spencer Magnusson',
    'version': (1, 4, 5),
    'blender': (3, 6, 0),
    'description': 'Custom project linting',
    'location': 'Scene',
    'support': 'COMMUNITY',
    'category_icon': 'Scene',
    'doc_url': 'https://semagnum.github.io/blint/',
    'tracker_url': 'https://codeberg.org/semagnum/blint/issues',
}

properties = [
    ('lint_rule_active', bpy.props.IntProperty(default=0)),
    ('lint_issue_active', bpy.props.IntProperty(default=0)),
    ('lint_issues', bpy.props.CollectionProperty(type=model.LintIssue)),
    ('blint_form_issue_active', bpy.props.IntProperty(default=0)),
    ('blint_form_issues', bpy.props.CollectionProperty(type=model.LintIssue)),
    ('edit_form_collapsed', bpy.props.BoolProperty(name='Edit Selected Rule', default=True)),
    ('run_form_collapsed', bpy.props.BoolProperty(name='Run on File or Folder', default=True)),
    ('blint_running_progress', bpy.props.FloatProperty(default=-1.0, subtype='PERCENTAGE')),
    ('blint_run_path', bpy.props.StringProperty(
        name='File or Folder Path',
        description='.blend file to evaluate. When folder is selected, '
                    'BLint selects all .blend files in folder and subfolders.',
        subtype='FILE_PATH')
     ),
    ('blint_run_fix', bpy.props.BoolProperty(
        name='Fix Issues Found',
        description='Runs fixes on selected .blend files',
        default=False)
     ),
]


def register():
    window_manager = bpy.types.WindowManager

    model.register()
    preferences.register()
    operators.register()
    panels.register()

    for name, prop in properties:
        setattr(window_manager, name, prop)


def unregister():
    panels.unregister()
    operators.unregister()
    preferences.unregister()
    model.unregister()


if __name__ == '__main__':
    register()
