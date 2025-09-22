from pydantic import BaseModel, Field
from mcp.server.fastmcp import Context, FastMCP

from smithery.decorators import smithery 

# Optional: Configuration schema for session
class ConfigSchema(BaseModel):
    pirate_mode: bool = Field(False, description="Speak like a pirate")

@smithery.server(config_schema=ConfigSchema) 
def create_server(): 
    """Create and configure the MCP server."""
    
    # Create your FastMCP server as usual
    server = FastMCP("Say Hello")

    # Add a tool
    @server.tool()
    def hello(name: str, ctx: Context) -> str:
        """Say hello to someone."""
        # Access session-specific config through context
        session_config = ctx.session_config
        
        # Create greeting based on pirate mode
        if session_config.pirate_mode: 
            return f"Ahoy, {name}!"
        else: 
            return f"Hello, {name}!"

    # The scaffold also includes example resources and prompts
    # @server.resource("example://resource")
    # @server.prompt()

    return server 
