"""Data and utility classes used by BLint."""

_needs_reload = 'bpy' in locals()

import bpy

from . import lint_issue, lint_rule

if _needs_reload:
    import importlib
    importlib.reload(lint_issue)
    importlib.reload(lint_rule)

LintIssue = lint_issue.LintIssue
LintRule = lint_rule.LintRule
get_sort_value = lint_issue.get_sort_value

__all__ = (
    'LintIssue',
    'LintRule',
    'get_sort_value',
)


_registration_order = [
    lint_issue.LintIssue,
    lint_rule.LintRule
]

if len(bpy.utils.register_classes_factory(_registration_order)) != 0:
    register, unregister = bpy.utils.register_classes_factory(_registration_order)
