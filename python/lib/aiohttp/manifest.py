# micropython-lib's aiohttp (python-ecosys/aiohttp, MIT), the same as its own
# manifest but with the two files named in a fixed order: a whole package is
# frozen in the order the file system lists it, which differs between
# machines and would change the generated tables.
metadata(
    description="HTTP client module for MicroPython asyncio module",
    version="0.0.8",
    pypi="aiohttp",
)

package("aiohttp", ("aiohttp_ws.py", "__init__.py"), base_path="$(MPY_LIB_DIR)/python-ecosys/aiohttp")
