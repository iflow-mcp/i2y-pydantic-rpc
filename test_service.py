#!/usr/bin/env python3
"""Simple MCP test service for local testing."""

from pydantic_rpc import Message
from pydantic_rpc.mcp import MCPExporter


class TestRequest(Message):
    """Test request message."""

    message: str


class TestResponse(Message):
    """Test response message."""

    result: str


class TestService:
    """Test service for MCP testing."""

    def echo(self, request: TestRequest) -> TestResponse:
        """Echo the input message."""
        return TestResponse(result=f"Echo: {request.message}")

    def greet(self) -> TestResponse:
        """Return a greeting."""
        return TestResponse(result="Hello from MCP service!")


if __name__ == "__main__":
    service = TestService()
    mcp = MCPExporter(
        service,
        name="Test Service",
        description="Test service for MCP testing",
    )
    mcp.run_stdio()