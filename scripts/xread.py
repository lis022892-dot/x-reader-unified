#!/usr/bin/env python3
"""x-reader-unified — one CLI for login-free X + light multi-platform reading.

Unified entry point; all commands live in xkit_core.py (MIT base:
Jonnyhlkw/muse-xkit, extended for this pack — see ../NOTICE.md).

  xread.py read <url>                  single post (+ X Article full text)
  xread.py thread <url>                author self-thread unrolled
  xread.py comments <url> --sort likes hot comments first
  xread.py scrape <handle>             account timeline
  xread.py user|media|following <h>    profile / media posts / following
  xread.py search "<query>"            keyword search (free chain first)
  xread.py trends|hot|watch|status     trends / CN hot lists / velocity / health
  xread.py batch <file>                many post URLs, one per line
  xread.py web <url>                   YouTube/Bilibili/generic article (light)
"""
import os
import runpy
import sys

if __name__ == "__main__":
    sys.argv[0] = "xread"
    runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "xkit_core.py"),
                   run_name="__main__")
