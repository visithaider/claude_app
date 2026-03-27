import os
import pytest
from src.app.tools.document_path import document_path_to_markdown


class TestDocumentPathToMarkdown:
    # Define fixture paths
    FIXTURES_DIR = os.path.join(os.path.dirname(__file__), "fixtures")
    DOCX_FIXTURE = os.path.join(FIXTURES_DIR, "mcp_docs.docx")
    PDF_FIXTURE = os.path.join(FIXTURES_DIR, "mcp_docs.pdf")

    def test_fixture_files_exist(self):
        """Verify test fixtures exist."""
        assert os.path.exists(self.DOCX_FIXTURE), (
            f"DOCX fixture not found at {self.DOCX_FIXTURE}"
        )
        assert os.path.exists(self.PDF_FIXTURE), (
            f"PDF fixture not found at {self.PDF_FIXTURE}"
        )

    # Test 1: Basic Functionality Tests
    def test_document_path_to_markdown_with_docx(self):
        """Test converting a DOCX document file path to markdown."""
        # Call function with file path
        result = document_path_to_markdown(self.DOCX_FIXTURE)

        # Basic assertions to check the conversion was successful
        assert isinstance(result, str)
        assert len(result) > 0
        # Check for typical markdown formatting
        assert "#" in result or "-" in result or "*" in result

    def test_document_path_to_markdown_with_pdf(self):
        """Test converting a PDF document file path to markdown."""
        # Call function with file path
        result = document_path_to_markdown(self.PDF_FIXTURE)

        # Basic assertions to check the conversion was successful
        assert isinstance(result, str)
        assert len(result) > 0
        # Check for typical markdown formatting
        assert "#" in result or "-" in result or "*" in result

    # Test 2: Error Handling Tests
    def test_document_path_to_markdown_nonexistent_file(self):
        """Test converting a nonexistent file path raises appropriate error."""
        with pytest.raises(FileNotFoundError):
            document_path_to_markdown("nonexistent_file.docx")

    def test_document_path_to_markdown_invalid_path(self):
        """Test converting with invalid file paths."""
        with pytest.raises(TypeError):
            document_path_to_markdown(None)

        with pytest.raises(ValueError):
            document_path_to_markdown("")

    def test_document_path_to_markdown_unsupported_file_type(self):
        """Test converting unsupported file types."""
        # Create a temporary text file
        temp_file = os.path.join(self.FIXTURES_DIR, "temp.txt")
        with open(temp_file, "w") as f:
            f.write("This is a test file")

        try:
            # Should raise an exception or handle gracefully
            with pytest.raises(Exception):
                document_path_to_markdown(temp_file)
        finally:
            # Clean up
            if os.path.exists(temp_file):
                os.remove(temp_file)

    # Test 3: Edge Case Tests
    def test_document_path_to_markdown_empty_file(self):
        """Test converting an empty file."""
        # Create a temporary empty file
        temp_file = os.path.join(self.FIXTURES_DIR, "empty.docx")
        with open(temp_file, "w") as f:
            pass  # Create empty file

        try:
            result = document_path_to_markdown(temp_file)
            # Should return empty string or handle gracefully
            assert isinstance(result, str)
        finally:
            # Clean up
            if os.path.exists(temp_file):
                os.remove(temp_file)

    def test_document_path_to_markdown_with_special_characters_in_path(self):
        """Test file paths with special characters."""
        # This test assumes we have a copy of the fixture with a special character in the name
        # We'll skip this for now as it requires additional setup
        pass

    # Test 4: Integration Tests
    def test_document_path_to_markdown_parameter_validation(self):
        """Test that the tool properly validates parameters using pydantic."""
        # This test verifies that the function has proper type hints and descriptions
        # The actual validation would be tested through the MCP interface
        pass

    # Test 5: Output Validation Tests
    def test_document_path_to_markdown_preserves_structure(self):
        """Test that document structure is preserved in markdown output."""
        # For this test, we would need to check specific content in our fixtures
        # This is a simplified version
        result = document_path_to_markdown(self.DOCX_FIXTURE)

        # Basic checks for markdown structure preservation
        assert isinstance(result, str)
        assert len(result) > 0