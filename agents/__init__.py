"""
Agent Crews for Vinay's AI Decision Intelligence Platform
"""

from .revenue_agent import create_revenue_crew
from .investor_agent import create_investor_crew
from .telesales_agent import create_telesales_crew

__all__ = [
    'create_revenue_crew',
    'create_investor_crew',
    'create_telesales_crew'
]

# Optional: Version info
__version__ = "1.0.0"