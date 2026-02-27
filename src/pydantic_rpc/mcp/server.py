"""MCP server entry point for pydantic-rpc."""

import sys
from pydantic_rpc.mcp.exporter import MCPExporter


def main():
    """
    Main entry point for MCP server.
    This expects a service module and class to be provided as command-line arguments.
    Example: python -m pydantic_rpc.mcp myapp.services.MyService
    """
    if len(sys.argv) < 2:
        print("Usage: python -m pydantic_rpc.mcp <module.path.to.ServiceClass>")
        print("Example: python -m pydantic_rpc.mcp myapp.services.MyService")
        sys.exit(1)

    # Import the service class
    service_path = sys.argv[1]
    module_path, class_name = service_path.rsplit(".", 1)

    try:
        module = __import__(module_path, fromlist=[class_name])
        service_class = getattr(module, class_name)
        service_instance = service_class()
    except Exception as e:
        print(f"Error loading service: {e}")
        sys.exit(1)

    # Create and run MCP exporter
    mcp = MCPExporter(service_instance)
    mcp.run_stdio()


if __name__ == "__main__":
    main()