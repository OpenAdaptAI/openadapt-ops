"""A model-free MCP client for the synthetic referral in task.json."""
import asyncio
import os
import re

from mcp import ClientSession
from mcp.client.streamable_http import streamable_http_client
from mcp.shared._httpx_utils import create_mcp_http_client


async def main():
    task = os.environ["OPENADAPT_TASK"]
    patient = task.split("referral for ", 1)[1].split(", start", 1)[0]
    note = task.split("this note: ", 1)[1].strip()
    headers = {"Authorization": "Bearer " + os.environ["OPENADAPT_MCP_TOKEN"]}
    async with (
        create_mcp_http_client(headers=headers) as http,
        streamable_http_client(os.environ["OPENADAPT_MCP_URL"], http_client=http) as streams,
        ClientSession(streams[0], streams[1]) as client,
    ):
        await client.initialize()

        async def call(tool, **args):
            result = await client.call_tool(tool, args)
            text = "".join(getattr(item, "text", "") for item in result.content)
            if getattr(result, "is_error", getattr(result, "isError", False)) or text.startswith("Stopped:"):
                raise RuntimeError(text)
            return text

        page = await call("observe")
        for label in ("Open", "New Encounter", "Triage", "Note", "Save Encounter"):
            matches = [
                match[1] for line in page.splitlines()
                if (label != "Open" or patient in line)
                and (match := re.search(r'\[(e\d+)\] \S+ "' + label + '"', line))
            ]
            if len(matches) != 1:
                raise RuntimeError(f"Expected one {label} control")
            if label == "Note":
                page = await call("type_text", ref=matches[0], text=note)
            else:
                page = await call("click", ref=matches[0])
        if "Encounter saved" not in page:
            raise RuntimeError("Check the record before trying again")
        await call("finish", summary="Submitted the note")


if __name__ == "__main__":
    asyncio.run(main())
