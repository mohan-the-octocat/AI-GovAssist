import sys
import os
import pytest

# Add source path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.core.bot_logic import BotLogic

def test_menu_navigation():
    bot = BotLogic()
    # Test Hi/Menu
    response = bot.process_message("Hi", "user1")
    assert "Financial Security" in response
    assert "Health & Life Insurance" in response
    assert "Mobility & Home Healthcare" in response

def test_financial_category():
    bot = BotLogic()
    response = bot.process_message("1", "user1")
    assert "IGNOAPS" in response
    assert "BPL" in response

def test_insurance_category():
    bot = BotLogic()
    response = bot.process_message("2", "user1")
    # Should contain the new Ayushman Bharat scheme
    assert "Ayushman Bharat" in response
    assert "Senior Citizens 70+" in response
    # Should NOT contain PMJJBY (as we removed it)
    assert "PMJJBY" not in response

def test_mobility_category():
    bot = BotLogic()
    response = bot.process_message("3", "user1")
    assert "Rashtriya Vayoshri Yojana" in response
    assert "aids" in response

def test_invalid_input():
    bot = BotLogic()
    response = bot.process_message("xyz", "user1")
    assert "Menu" in response
