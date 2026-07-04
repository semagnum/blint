_needs_reload = 'pref_access' in locals()

import bpy

from . import (
    issue_fix,
    rule_reload,
    select_icon,
    select_iterator,
    rule_context,
    rule_create,
    rule_delete,
    run_on_files
)


if _needs_reload:
    import importlib
    for operator_module in (
        issue_fix,
        rule_reload,
        select_icon,
        select_iterator,
        rule_context,
        rule_create,
        rule_delete,
        run_on_files
    ):
        importlib.reload(operator_module)


_registration_order = [
    select_iterator.BT_OT_SelectIterator,
    select_icon.BT_OT_SelectIcon,
    select_icon.BT_OT_IconSelection,
    rule_context.BT_OT_ContextRule,
    rule_context.UI_MT_button_context_menu,
    rule_create.BT_OT_CreateRule,
    rule_delete.BT_OT_DeleteRule,
    rule_reload.BT_OT_ReloadRules,
    rule_reload.BT_OT_SaveRules,
    rule_reload.BT_OT_SaveRulesAs,
    issue_fix.BT_OT_FixIssue,
    issue_fix.BT_OT_DebugFixIssue,
    issue_fix.BT_OT_FixIssueAll,
    run_on_files.BT_OT_RunOnFiles
]

if len(bpy.utils.register_classes_factory(_registration_order)) != 0:
    _register, _unregister = bpy.utils.register_classes_factory(_registration_order)


def register_reload():
    bpy.ops.blint.reload_rules()


def register():
    _register()
    bpy.types.UI_MT_button_context_menu.append(rule_context.menu_func)

    bpy.app.timers.register(register_reload, first_interval=1)


def unregister():
    bpy.types.UI_MT_button_context_menu.remove(rule_context.menu_func)
    _unregister()
