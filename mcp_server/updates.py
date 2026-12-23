"""Watch the process snapshot from the transport event loop, including Flask-triggered refreshes."""

import asyncio
import logging
import os
from contextlib import asynccontextmanager, suppress

from mcp.server.subscriptions import ResourceUpdated

from .catalog import catalog


async def publish(bus, before, after):
    await bus.publish(ResourceUpdated(uri="oomp://catalog/summary"))
    for key in sorted(before.entries.keys() | after.entries.keys()):
        if before.entries.get(key) == after.entries.get(key):
            continue
        identifiers = {key}
        for db in (before, after):
            record = db.records.get(key, {})
            for field in ("short_code", "legacy_short_code"):
                if record.get(field):
                    identifiers.add(str(record[field]))
        for identifier in sorted(identifiers):
            await bus.publish(ResourceUpdated(uri=f"oomp://components/{identifier}"))


async def watch(bus, interval, previous):
    loop = asyncio.get_running_loop()
    next_scan = loop.time() + interval
    while True:
        await asyncio.sleep(0.5)
        if interval and loop.time() >= next_scan:
            try:
                await asyncio.to_thread(catalog.refresh)
            except Exception:
                logging.exception("Catalogue rescan failed")
            next_scan = loop.time() + interval
        current = catalog()
        if previous is not current:
            await publish(bus, previous, current)
            previous = current


@asynccontextmanager
async def monitor(server):
    interval = int(os.getenv("OOMP_REFRESH_SECONDS", "60"))
    if interval < 0:
        raise ValueError("OOMP_REFRESH_SECONDS must be nonnegative")
    task = asyncio.create_task(watch(server.events, interval, await asyncio.to_thread(catalog)))
    try:
        yield
    finally:
        task.cancel()
        with suppress(asyncio.CancelledError):
            await task
