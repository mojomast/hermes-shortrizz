"""Hermes plugin entrypoint for Shortrizz. Registers the skill and the shortrizz_* tools."""

import sys
from pathlib import Path

_HERE = Path(__file__).resolve().parent
if str(_HERE) not in sys.path:
    sys.path.insert(0, str(_HERE))



from hermes_sdk import Plugin
from shortrizz import hermes_adapter as _sdk

plugin = Plugin()
_sdk.activate(plugin)
_sdk.register_skills(plugin, Path(__file__).resolve().parent)


class _Declarations:
    def register_tool(self, *, output_schema=None, **kwargs):
        _sdk.add_tool(plugin, **kwargs)


from shortrizz.hermes_tools import register_tools
register_tools(_Declarations())
