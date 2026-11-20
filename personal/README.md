# Personal

`track_queries.py` reads Claude Code logs under the home directory and writes a cost CSV in `personal/.ai-data/`. The router does not load this script. A consumer who links `ai-coding-tools` does not receive this directory. It is not part of the submodule contract.
