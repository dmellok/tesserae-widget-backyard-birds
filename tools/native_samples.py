"""Separate the illustrated birds in the shipped lg screenshot into RGBA PNGs.

Run with the Tesserae server on PYTHONPATH and a destination directory.
The loose boundaries exclude the captions and neighbouring birds. The
outline itself comes from the paper colour, including the fine sprigs.
"""

import sys
from pathlib import Path

from PIL import Image, ImageDraw

from app.native_matte import cutout


# Coordinates in the original 1200 by 800 sheet.
REGIONS = {
    "lorikeet": [
        (619, 307),
        (613, 298),
        (642, 188),
        (682, 145),
        (882, 150),
        (882, 251),
        (832, 259),
        (815, 280),
        (853, 313),
        (849, 341),
        (829, 384),
        (810, 383),
        (754, 305),
        (709, 310),
        (683, 360),
        (671, 345),
        (656, 337),
    ],
    "cockatoo": [
        (383, 392),
        (403, 299),
        (456, 278),
        (465, 216),
        (499, 223),
        (507, 198),
        (592, 220),
        (617, 233),
        (611, 288),
        (574, 323),
        (636, 318),
        (650, 330),
        (680, 381),
        (691, 442),
        (619, 490),
        (571, 510),
        (476, 533),
        (432, 530),
        (402, 487),
        (399, 453),
        (412, 432),
        (400, 419),
    ],
    "kookaburra": [
        (150, 351),
        (180, 203),
        (277, 212),
        (292, 271),
        (433, 183),
        (449, 227),
        (417, 291),
        (383, 330),
        (385, 385),
        (406, 434),
        (397, 479),
        (378, 507),
        (167, 510),
    ],
    "magpie": [
        (818, 280),
        (851, 261),
        (947, 250),
        (1044, 271),
        (1042, 323),
        (968, 355),
        (926, 446),
        (874, 445),
        (843, 351),
        (857, 309),
    ],
    "wattlebird": [
        (611, 490),
        (662, 478),
        (664, 451),
        (725, 462),
        (785, 399),
        (834, 408),
        (832, 496),
        (842, 619),
        (760, 640),
        (637, 630),
    ],
    "miner": [
        (374, 568),
        (414, 529),
        (422, 554),
        (527, 555),
        (581, 690),
        (551, 705),
        (507, 672),
        (413, 673),
    ],
    "fairywren": [(460, 47), (522, 43), (553, 101), (552, 146), (541, 181), (466, 184)],
    "pardalote": [(555, 92), (572, 47), (659, 41), (662, 145), (602, 151), (557, 145)],
}


NAMES = {
    "Trichoglossus moluccanus": "lorikeet",
    "Cacatua galerita": "cockatoo",
    "Dacelo novaeguineae": "kookaburra",
    "Gymnorhina tibicen": "magpie",
    "Anthochaera carunculata": "wattlebird",
    "Manorina melanocephala": "miner",
    "Malurus cyaneus": "fairywren",
    "Pardalotus punctatus": "pardalote",
}


def birds():
    sheet = Image.open(
        Path(__file__).resolve().parents[1] / "screenshots/lg.png"
    ).convert("RGB")
    for name, boundary in REGIONS.items():
        mask = Image.new("L", sheet.size)
        ImageDraw.Draw(mask).polygon(boundary, fill=255)
        isolated = Image.new("RGB", sheet.size, sheet.getpixel((0, 0)))
        isolated.paste(sheet, mask=mask)
        crop = mask.getbbox()
        # The cockatoo's crown is almost the same colour as the stock.
        protect = Image.new("L", sheet.size)
        if name == "cockatoo":
            ImageDraw.Draw(protect).polygon(
                [
                    (536, 252),
                    (551, 239),
                    (573, 232),
                    (602, 238),
                    (610, 249),
                    (597, 269),
                    (581, 307),
                    (565, 379),
                    (488, 430),
                    (450, 438),
                    (468, 352),
                    (522, 309),
                ],
                fill=255,
            )
        yield (
            name,
            cutout(
                isolated.crop(crop), threshold=15, trim=1.05, protect=protect.crop(crop)
            ),
        )


def main(folder: Path) -> None:
    folder.mkdir(parents=True, exist_ok=True)
    for name, bird in birds():
        bird.save(folder / f"{name}.png")


if __name__ == "__main__":
    main(Path(sys.argv[1]))
