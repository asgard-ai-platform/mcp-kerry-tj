#!/usr/bin/env python3
from app import mcp

import tools.edi_tools  # noqa: F401
import tools.tracing_tools  # noqa: F401


def main():
    mcp.run()


if __name__ == "__main__":
    main()
