"""Get AEMET OpenData regional weather radar map closest to coordinates."""

import asyncio
import timeit

from _secrets import AEMET_COORDS, AEMET_DATA_DIR, AEMET_OPTIONS
import aiohttp

from aemet_opendata.const import ATTR_BYTES, ATTR_DATA, ATTR_TYPE
from aemet_opendata.exceptions import AuthError
from aemet_opendata.helpers import parse_data_type_ext
from aemet_opendata.interface import AEMET


async def main():
    """AEMET OpenData client example."""

    async with aiohttp.ClientSession() as aiohttp_session:
        client = AEMET(aiohttp_session, AEMET_OPTIONS)

        client.set_api_data_dir(AEMET_DATA_DIR)

        try:
            region = client.get_radar_region_by_coordinates(*AEMET_COORDS)
            print(f"Closest radar region: {region}")

            api_start = timeit.default_timer()
            regional_radar = await client.get_radar_map(region)
            api_end = timeit.default_timer()
            print(f"Get Regional Radar time: {api_end - api_start}")

            regional_radar_data = regional_radar.get(ATTR_DATA, {})
            file_ext = parse_data_type_ext(regional_radar_data.get(ATTR_TYPE))

            with open(f"regional-radar-{region}.{file_ext}", "wb") as radar_file:
                radar_file.write(regional_radar_data.get(ATTR_BYTES))
                radar_file.close()
        except AuthError:
            print("API authentication error.")


if __name__ == "__main__":
    asyncio.run(main())
