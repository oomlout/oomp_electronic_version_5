import asyncio

from mcp_server.catalog import catalog


async def working() -> dict:
    """Rescan generated parts now and report added, removed, updated and invalid counts. Source files stay unchanged."""
    return await asyncio.to_thread(catalog.refresh)
