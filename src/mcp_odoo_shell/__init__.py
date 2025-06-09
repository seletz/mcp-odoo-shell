"""
MCP Odoo Shell Package
======================

A Model Context Protocol (MCP) server that provides access to an Odoo shell environment.
"""

__version__ = "0.1.0"

from .shell_manager import OdooShellManager
from .server import get_shell_manager, reset_shell_manager, mcp
from .tools import execute_odoo_code, reset_odoo_shell, list_odoo_models, odoo_model_info
from .main import main

__all__ = [
    "OdooShellManager",
    "get_shell_manager", 
    "reset_shell_manager",
    "mcp",
    "execute_odoo_code",
    "reset_odoo_shell", 
    "list_odoo_models",
    "odoo_model_info",
    "main",
]