# Licensed under the GPL: https://www.gnu.org/licenses/old-licenses/gpl-2.0.html
# For details: https://github.com/pylint-dev/pylint/blob/main/LICENSE
# Copyright (c) https://github.com/pylint-dev/pylint/blob/main/CONTRIBUTORS.txt

"""Definition of an Argument class and transformers for various argument types.

An Argument instance represents a pylint option to be handled by an argparse.ArgumentParser
"""

from __future__ import annotations

import argparse
import os
import pathlib
import re
from collections.abc import Callable
from glob import glob
from typing import Any, Literal, Pattern, Sequence, Tuple, Union

from pylint import interfaces
from pylint import utils as pylint_utils
from pylint.config.callback_actions import _CallbackAction
from pylint.config.deprecation_actions import _NewNamesAction, _OldNamesAction

class _Argument:
    """Holds information about an option to be parsed by argparse."""

    def __init__(
        self,
        *,
        name: str,
        default: Any,
        help_: str,
        action: str | type[argparse.Action],
        const: Any = None,
        choices: Sequence[Any] | None = None,
        metavar: str | None = None,
        type: Callable[[str], Any] | None = None,
        short_name: str | None = None,
        group: str | None = None,
        level: interfaces.CONFIDENCE_LEVEL = 0,
        require_training_wheels: bool = False,
        require_py3k: bool = False,
        deprecated: bool = False,
        removed_action: str | None = None,
        removed_message: str | None = None,
        new_names: list[str] | None = None,
        hide_help: bool = False,
    ) -> None:
        self.name = name
        self.default = default
        self.help = help_
        self.action = action
        self.const = const
        self.choices = choices
        self.metavar = metavar
        self.type = type
        self.short_name = short_name
        self.group = group
        self.level = level
        self.require_training_wheels = require_training_wheels
        self.require_py3k = require_py3k
        self.deprecated = deprecated
        self.removed_action = removed_action
        self.removed_message = removed_message
        self.new_names = new_names
        self.hide_help = hide_help

    def to_argparse(self) -> dict[str, Any]:
        """Convert this argument to a dictionary that can be passed to argparse."""
        result = {
            "help": self.help,
            "default": self.default,
            "action": self.action,
        }
        if self.const is not None:
            result["const"] = self.const
        if self.choices is not None:
            result["choices"] = self.choices
        if self.metavar is not None:
            result["metavar"] = self.metavar
        if self.type is not None:
            result["type"] = self.type
        if self.level != 0:
            result["level"] = self.level
        if self.require_training_wheels:
            result["require_training_wheels"] = True
        if self.require_py3k:
            result["require_py3k"] = True
        if self.deprecated:
            result["deprecated"] = True
        if self.removed_action:
            result["removed_action"] = self.removed_action
        if self.removed_message:
            result["removed_message"] = self.removed_message
        if self.new_names:
            result["new_names"] = self.new_names
        return result

    def add_to_parser(self, parser: argparse.ArgumentParser) -> None:
        """Add this argument to an argparse parser."""
        names = [f"--{self.name.replace('_', '-')}"]
        if self.short_name:
            names.append(f"-{self.short_name}")
        parser.add_argument(*names, **self.to_argparse())

class _CallableArgument(_Argument):
    """Holds information about a callable option to be parsed by argparse."""

    def __init__(
        self,
        *,
        name: str,
        default: Any,
        arg_help: str,
        action: str | type[argparse.Action],
        callback: Callable[..., Any],
        const: Any = None,
        choices: Sequence[Any] | None = None,
        metavar: str | None = None,
        type: Callable[[str], Any] | None = None,
        short_name: str | None = None,
        group: str | None = None,
        level: interfaces.CONFIDENCE_LEVEL = 0,
        require_training_wheels: bool = False,
        require_py3k: bool = False,
        deprecated: bool = False,
        removed_action: str | None = None,
        removed_message: str | None = None,
        new_names: list[str] | None = None,
        hide_help: bool = False,
        flags: list[str] | None = None,
    ) -> None:
        super().__init__(
            name=name,
            default=default,
            help_=arg_help,
            action=action,
            const=const,
            choices=choices,
            metavar=metavar,
            type=type,
            short_name=short_name,
            group=group,
            level=level,
            require_training_wheels=require_training_wheels,
            require_py3k=require_py3k,
            deprecated=deprecated,
            removed_action=removed_action,
            removed_message=removed_message,
            new_names=new_names,
            hide_help=hide_help,
        )
        self.callback = callback
        self.flags = flags or []

    def to_argparse(self) -> dict[str, Any]:
        result = super().to_argparse()
        result["action"] = _CallbackAction
        result["callback"] = self.callback
        return result

# ... (keep all the other classes)


class _ExtendArgument(_Argument):
    """Holds information about an extend option to be parsed by argparse."""

    def __init__(
        self,
        *,
        name: str,
        default: Any,
        help_: str,
        action: str | type[argparse.Action],
        const: Any = None,
        choices: Sequence[Any] | None = None,
        metavar: str | None = None,
        type: Callable[[str], Any] | None = None,
        short_name: str | None = None,
        group: str | None = None,
        level: interfaces.CONFIDENCE_LEVEL = 0,
        require_training_wheels: bool = False,
        require_py3k: bool = False,
        deprecated: bool = False,
        removed_action: str | None = None,
        removed_message: str | None = None,
        new_names: list[str] | None = None,
        hide_help: bool = False,
    ) -> None:
        super().__init__(
            name=name,
            default=default,
            help_=help_,
            action=action,
            const=const,
            choices=choices,
            metavar=metavar,
            type=type,
            short_name=short_name,
            group=group,
            level=level,
            require_training_wheels=require_training_wheels,
            require_py3k=require_py3k,
            deprecated=deprecated,
            removed_action=removed_action,
            removed_message=removed_message,
            new_names=new_names,
            hide_help=hide_help,
        )

    def to_argparse(self) -> dict[str, Any]:
        result = super().to_argparse()
        result["action"] = "extend"
        return result


class _StoreArgument(_Argument):
    """Holds information about a store option to be parsed by argparse."""

    def __init__(
        self,
        *,
        name: str,
        default: Any,
        help_: str,
        action: str | type[argparse.Action] = "store",
        const: Any = None,
        choices: Sequence[Any] | None = None,
        metavar: str | None = None,
        type: Callable[[str], Any] | None = None,
        short_name: str | None = None,
        group: str | None = None,
        level: interfaces.CONFIDENCE_LEVEL = 0,
        require_training_wheels: bool = False,
        require_py3k: bool = False,
        deprecated: bool = False,
        removed_action: str | None = None,
        removed_message: str | None = None,
        new_names: list[str] | None = None,
        hide_help: bool = False,
    ) -> None:
        super().__init__(
            name=name,
            default=default,
            help_=help_,
            action=action,
            const=const,
            choices=choices,
            metavar=metavar,
            type=type,
            short_name=short_name,
            group=group,
            level=level,
            require_training_wheels=require_training_wheels,
            require_py3k=require_py3k,
            deprecated=deprecated,
            removed_action=removed_action,
            removed_message=removed_message,
            new_names=new_names,
            hide_help=hide_help,
        )


class _StoreNewNamesArgument(_StoreArgument):
    """Holds information about a store option with new names to be parsed by argparse."""

    def __init__(
        self,
        *,
        name: str,
        default: Any,
        help_: str,
        action: str | type[argparse.Action] = "store",
        const: Any = None,
        choices: Sequence[Any] | None = None,
        metavar: str | None = None,
        type: Callable[[str], Any] | None = None,
        short_name: str | None = None,
        group: str | None = None,
        level: interfaces.CONFIDENCE_LEVEL = 0,
        require_training_wheels: bool = False,
        require_py3k: bool = False,
        deprecated: bool = False,
        removed_action: str | None = None,
        removed_message: str | None = None,
        new_names: list[str],
        hide_help: bool = False,
    ) -> None:
        super().__init__(
            name=name,
            default=default,
            help_=help_,
            action=action,
            const=const,
            choices=choices,
            metavar=metavar,
            type=type,
            short_name=short_name,
            group=group,
            level=level,
            require_training_wheels=require_training_wheels,
            require_py3k=require_py3k,
            deprecated=deprecated,
            removed_action=removed_action,
            removed_message=removed_message,
            new_names=new_names,
            hide_help=hide_help,
        )

    def to_argparse(self) -> dict[str, Any]:
        result = super().to_argparse()
        result["action"] = _NewNamesAction
        result["new_names"] = self.new_names
        return result

