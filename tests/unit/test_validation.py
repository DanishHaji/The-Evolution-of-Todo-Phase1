"""Unit tests for ValidationAgent.

Tests all validation methods to ensure proper input validation
and error message generation.
"""

import pytest
from src.agents.validation import ValidationAgent


class TestValidateTitle:
    """Test cases for validate_title method."""

    def test_valid_title(self):
        """Test validation passes for valid title."""
        is_valid, error_msg = ValidationAgent.validate_title("Valid Task Title")

        assert is_valid is True
        assert error_msg == ""

    def test_valid_title_with_special_chars(self):
        """Test validation passes for title with special characters."""
        is_valid, error_msg = ValidationAgent.validate_title("Task #1 - Important!")

        assert is_valid is True
        assert error_msg == ""

    def test_none_title(self):
        """Test validation fails for None title."""
        is_valid, error_msg = ValidationAgent.validate_title(None)

        assert is_valid is False
        assert "cannot be None" in error_msg

    def test_empty_string_title(self):
        """Test validation fails for empty string title."""
        is_valid, error_msg = ValidationAgent.validate_title("")

        assert is_valid is False
        assert "empty" in error_msg.lower()

    def test_whitespace_only_title(self):
        """Test validation fails for whitespace-only title."""
        is_valid, error_msg = ValidationAgent.validate_title("   \t\n   ")

        assert is_valid is False
        assert "empty" in error_msg.lower() or "whitespace" in error_msg.lower()

    def test_non_string_title(self):
        """Test validation fails for non-string title."""
        is_valid, error_msg = ValidationAgent.validate_title(123)

        assert is_valid is False
        assert "string" in error_msg.lower()


class TestValidateDescription:
    """Test cases for validate_description method."""

    def test_valid_description(self):
        """Test validation passes for valid description."""
        is_valid, error_msg = ValidationAgent.validate_description("This is a valid description")

        assert is_valid is True
        assert error_msg == ""

    def test_valid_long_description(self):
        """Test validation passes for long description."""
        long_desc = "A" * 500
        is_valid, error_msg = ValidationAgent.validate_description(long_desc)

        assert is_valid is True
        assert error_msg == ""

    def test_none_description(self):
        """Test validation fails for None description."""
        is_valid, error_msg = ValidationAgent.validate_description(None)

        assert is_valid is False
        assert "cannot be None" in error_msg

    def test_empty_string_description(self):
        """Test validation fails for empty string description."""
        is_valid, error_msg = ValidationAgent.validate_description("")

        assert is_valid is False
        assert "empty" in error_msg.lower()

    def test_whitespace_only_description(self):
        """Test validation fails for whitespace-only description."""
        is_valid, error_msg = ValidationAgent.validate_description("     ")

        assert is_valid is False
        assert "empty" in error_msg.lower() or "whitespace" in error_msg.lower()

    def test_non_string_description(self):
        """Test validation fails for non-string description."""
        is_valid, error_msg = ValidationAgent.validate_description(456)

        assert is_valid is False
        assert "string" in error_msg.lower()


class TestValidateTaskId:
    """Test cases for validate_task_id method."""

    def test_valid_task_id(self):
        """Test validation passes for valid task ID."""
        existing_ids = [1, 2, 3, 4, 5]
        is_valid, error_msg = ValidationAgent.validate_task_id(3, existing_ids)

        assert is_valid is True
        assert error_msg == ""

    def test_valid_task_id_first_in_list(self):
        """Test validation passes for first ID in list."""
        existing_ids = [1, 2, 3]
        is_valid, error_msg = ValidationAgent.validate_task_id(1, existing_ids)

        assert is_valid is True
        assert error_msg == ""

    def test_valid_task_id_last_in_list(self):
        """Test validation passes for last ID in list."""
        existing_ids = [1, 2, 3]
        is_valid, error_msg = ValidationAgent.validate_task_id(3, existing_ids)

        assert is_valid is True
        assert error_msg == ""

    def test_none_task_id(self):
        """Test validation fails for None task ID."""
        existing_ids = [1, 2, 3]
        is_valid, error_msg = ValidationAgent.validate_task_id(None, existing_ids)

        assert is_valid is False
        assert "cannot be None" in error_msg

    def test_non_integer_task_id(self):
        """Test validation fails for non-integer task ID."""
        existing_ids = [1, 2, 3]
        is_valid, error_msg = ValidationAgent.validate_task_id("1", existing_ids)

        assert is_valid is False
        assert "integer" in error_msg.lower()

    def test_non_existent_task_id(self):
        """Test validation fails for non-existent task ID."""
        existing_ids = [1, 2, 3]
        is_valid, error_msg = ValidationAgent.validate_task_id(99, existing_ids)

        assert is_valid is False
        assert "does not exist" in error_msg
        assert "99" in error_msg

    def test_empty_existing_ids_list(self):
        """Test validation fails when no tasks exist."""
        existing_ids = []
        is_valid, error_msg = ValidationAgent.validate_task_id(1, existing_ids)

        assert is_valid is False
        assert "does not exist" in error_msg
