"""Cache immutable, hash-checked Tools for Assist source for contract tests."""

import hashlib
from pathlib import Path
from urllib.request import urlopen

COMMIT = "100e740b93a2a1a6d304329883937193a4571ac0"
REPOSITORY = "skye-harris/llm_intents"
DESTINATION = Path(__file__).resolve().parents[1] / ".cache/upstream/llm_intents"
FILES = {
    "base_tool.py": "73e6d784d7908c4e7be1b48ef18cd85b4ae7f4c94caa5a2c3278ca9c4fa23639",
    "base_web_search.py": (
        "dd1c44eff11d723f4f112cd5f27ac1e8c80d55085e4fa33531f50b4e3c0117a5"
    ),
    "brave_llm_context_search.py": (
        "c1d592c757e6e76904ecf0bd4aaa144f7f0bc97fa57d233f8487c39f16c6d9cc"
    ),
    "brave_web_search.py": (
        "c678b12ce8da761850f59342ef860deb9ef43372ab363efcf5f6f430e75cb77a"
    ),
    "cache.py": "7c08d86a9f95224d144b004a92af4c192bd9b29be0783e550cf871f853598e84",
    "calculator.py": "c820eb05f0d7b406bfcc379223fe210774ddc0edbf0c20b120f979335f04e0f0",
    "const.py": "bb972390afe294fe56c1c671d68119b6c5b1c9689668805d1fbf2ee75ca43725",
    "date_info.py": "fdb657fd6b7b7d174b3c3b418890a662cc68835af4ec7012cd63162fde682a71",
    "entity_history.py": (
        "2cef031a24871e554c1a4b01326cb452b6975a66b3f19ae930ee878f7e2265ac"
    ),
    "google_places.py": (
        "84f176682d86cb354aa753d19de7693e3fe5bcbb0599f295e9aee9e14f86ac82"
    ),
    "google_routes.py": (
        "b1b4d2fac4a0fb9d408659d43c42a4aca20bb016bafe47846a8d8c7fe53eed77"
    ),
    "home_control.py": (
        "1472dd8bfdc687aa2aa135ce25e145445416ee1d267d69c518ab6a912477a750"
    ),
    "llm_functions.py": (
        "ac817af1deaa4f7382778eab1de25276cd83e335d581c1aedff11854c83eb314"
    ),
    "play_media.py": "2f7b3919fa9d91fcb285b5151c5397eb5dc14c40526891862b443d2367ca31d4",
    "searxng_search.py": (
        "6a2ebe7a6b9bc869b7b43b8577b8810e2744bc37ae5f7b9d109b0f8e12e6e89b"
    ),
    "unit_converter.py": (
        "594b4c5c1d31c24ae4ef593d45c957ccf41bac33f137b897bce37d4fecfd35eb"
    ),
    "utils.py": "8affb0aa4af68019b42daa98d285c026c61b84d55e38a4e99f72ac68f1a1bb32",
    "weather.py": "e7934418c3c451669c476ea2dfbd9d379d8843f925f2a884fd3b8df00e7aaf16",
    "wikipedia.py": "871998a2f4c44bd50bf33c9e649840576613c17203a5357d4486927c5872dd3d",
    "youtube.py": "c4578f94ba0ac1473f330c0f366b3a52a33afc44d31a03f7c2c0a80401e83417",
}

RELEASE_COMMIT = "198e37885fe06e6452d2d6e26bc5e532b1686acc"
RELEASE_DESTINATION = DESTINATION.with_name("llm_intents-1.11.0")
RELEASE_FILES = {
    **FILES,
    "const.py": "908380a403c7a20e34053592fc514c87fa983de73a17c00687dd19482753490f",
    "llm_functions.py": (
        "3566d90b1d8961aa60431fbd4913f945cdffe167a56d07e5a36fd8dfc1b678ba"
    ),
    "tavily_search.py": (
        "a7a0d233360139f54fcfda520120f592b755e03afed82831de6f4b31cb44a0f3"
    ),
    "manifest.json": "3dc624a46e0f36e377161c053c9a1ebf951966c0390638a1214678ee791c2559",
}

V1_11_1_COMMIT = "5d2e76d72564fe378f32870bd311ca9460956281"
V1_11_1_DESTINATION = DESTINATION.with_name("llm_intents-1.11.1")
V1_11_1_FILES = {
    **RELEASE_FILES,
    "base_tool.py": "4c848a90ea5a8bde041a48e891c67c138c5b7367d48210ef7bd575fa990f0b39",
    "base_web_search.py": (
        "cfebffb4820455e4d5eaaace25e3ada22dc57b00e18e784917309606557a661f"
    ),
    "cache.py": "5cf20608e030f922ef1ee215ef0d3cc16d2e1c5eb7ee815e38e325c72c5e6995",
    "calculator.py": "ab655fb36b06f81a88322a9ec13cca462b16a395ec67e1cbd8d47f46f56905ae",
    "const.py": "361f5ba387bf438d5163c7c5f1bb9e64a45cc91b23b849029d75d9fade72efa8",
    "google_places.py": (
        "fd2861bdc43cf4cf7401c56eac78f93981ee3b6fafa94252a06f49adc4e2b0e5"
    ),
    "google_routes.py": (
        "18eafa69d6c28f70550ec5d96f4d8376fd537f68c10f6dbebd0c56dc2812ee77"
    ),
    "llm_functions.py": (
        "e0e714c8144a868aa3eee101134c475d2a6b2a813cd5ff7491dd5ad1ad7c33ea"
    ),
    "play_media.py": "deb10d28f3e4f7d609472eaec2d95c354abb8482eb60b6c4eadd1dd2056716ce",
    "searxng_search.py": (
        "40638aa59320c6a40c2b184e6ede5336a60f6700621eceb9b94b8b1020d1888b"
    ),
    "wikipedia.py": "54d26631a04bad3f0609980ad690af6fb40d75286cd2d56e54d460d1efb9c3b3",
    "youtube.py": "49410326f15576bb5949b342ca773707ab0b8183c581715f5331c079fff8861b",
    "manifest.json": "28134b2cf015f6f92d786747815dd341189a5b3524ce58a0a8e8953367f19770",
}


V1_13_0_COMMIT = "7ea53fac90a931e39263825fe6038739a544816d"
V1_13_0_DESTINATION = DESTINATION.with_name("llm_intents-1.13.0")
V1_13_0_FILES = {
    **V1_11_1_FILES,
    "base_tool.py": (
        "86e9de72175b2f2fc114080769ef3ab94c48fac09967cfb53b838b1d51b7ac43"
    ),
    "base_web_search.py": (
        "4c8e40745eac1d90606450f53a7ed4c8bd2e8b60cbdbcfb8bc3d92fbb05c6b08"
    ),
    "brave_llm_context_search.py": (
        "bf850a539473db897625115bb446fd654ad9a9b54ce0447256cadfee83aa475f"
    ),
    "brave_web_search.py": (
        "146f1340c989fd40b35eadf6fff693370636af5cbc6b9a48dd236b77ecf98670"
    ),
    "calculator.py": (
        "20848b84a3f9223f34629fdbaca9869c4326dd468b5d21504777e0a81c7a79ef"
    ),
    "const.py": ("09854dda813b88fb4b7a8d1c8586b67eafd1680b91054347e755a519e1e9ca7f"),
    "date_info.py": (
        "81f31efb60943542f7f1cf64d96d3adcb38d288989e795ecc59665efecc77eca"
    ),
    "entity_history.py": (
        "97f3e0cd1b7cce8fb0970749509d43d69c2ffa8e8ad4fe13ffed0e160b5abebb"
    ),
    "google_places.py": (
        "bf459fc7a57ca413d0f70b875c9207e62a3d099690d646327a4aaccb2cff04b5"
    ),
    "google_routes.py": (
        "9de77233725b2b7aeef5ca39193f93f6bfa7c04b9cf424f4c59c8c26a2b2c5ad"
    ),
    "manifest.json": (
        "cb27268400d032794ee8a61b97aafdbc497e04d09460ca6fb72731e06f100525"
    ),
    "play_media.py": (
        "3d27577539f42dd7defbd1e91cd4ff81329cda4a6ef297829a67fa252e55dd48"
    ),
    "searxng_search.py": (
        "14b99e26e396672d6937f3fb0c7f452a306b36e4b39758a59b93b163ba468d07"
    ),
    "tavily_search.py": (
        "9b2181bf8b8947ebec62bdb52fe96f6066225d00dfca7d503ece13f813f6f1e8"
    ),
    "unit_converter.py": (
        "244d0b892ede30ac1e16326b8e12f27f609d463d142b22c102edf97270fa1d1e"
    ),
    "weather.py": ("4dfdadbc23cca8b2b0e947e678073f10118d775e9c5f761fb0883a17bb571a3d"),
    "wikipedia.py": (
        "00ed8769bba0ddda845df8577c26174d95bee2f5a921a6a8ddce4615485636b8"
    ),
    "youtube.py": ("b6e90b24203f43c106e443bc695cfc8d5a4bdb52792a9da710ffaef4b66e3328"),
}


MASTER_COMMIT = "eb09d9787397fa1cf2bd6907cae4dda79bf941f3"
MASTER_SNAPSHOT = f"master-{MASTER_COMMIT[:7]}"
MASTER_DESTINATION = DESTINATION.with_name(f"llm_intents-{MASTER_SNAPSHOT}")
MASTER_FILES = {
    **V1_13_0_FILES,
    "const.py": ("961170018f823c90eeb1cbaa9c9e082f918d38759f617540e7c9597a44f4e44c"),
    "google_places.py": (
        "078ee623505f7b0cdd53a2ee11bab7a383916cb6392d37f3f72eeaff32c975c8"
    ),
    "google_routes.py": (
        "4db1b89e60455bf786be90dcbafbbe9073e0a97757c5868db73ec9c294941fe8"
    ),
    "keenable_search.py": (
        "b32a1cde316a54ea77ac14273479b9b184aea64f58f4c3344e7074c6e8f106a6"
    ),
    "llm_functions.py": (
        "6e80efc0bfb72a159a15a3b20d58cd11264b2b2a9cf2834fa4b7db0c996e7b3a"
    ),
    "searxng_search.py": (
        "eeda41ea0db02f35e106e9d4f84b508d46c1fc9e3802627b3488d59afe3b44ae"
    ),
    "weather.py": ("d38550fe270596bbe31e441aedae3650f6b8594a4df8f4dc308d6cae4a74ddfd"),
    "youtube.py": ("a5b0cfe84b40c6bfc177553c3a3c42e7e85d2d08d29bbe4846ece51185a15bd7"),
}

# Keep earlier releases for compatibility, and master only as an exact preview.
RELEASE_SNAPSHOTS = {
    "1.11.0": (RELEASE_COMMIT, RELEASE_FILES, RELEASE_DESTINATION),
    "1.11.1": (V1_11_1_COMMIT, V1_11_1_FILES, V1_11_1_DESTINATION),
    "1.13.0": (V1_13_0_COMMIT, V1_13_0_FILES, V1_13_0_DESTINATION),
    MASTER_SNAPSHOT: (MASTER_COMMIT, MASTER_FILES, MASTER_DESTINATION),
}


def fetch_snapshot(commit: str, files: dict[str, str], root: Path) -> None:
    """Preserve each snapshot and reuse only byte-identical, verified files."""
    for name, expected in files.items():
        destination = root / name
        if destination.exists():
            data = destination.read_bytes()
            if hashlib.sha256(data).hexdigest() == expected:
                print(f"Verified cached {root.name}/{name}")
                continue
        for cache in (
            DESTINATION,
            *(snapshot[2] for snapshot in RELEASE_SNAPSHOTS.values()),
        ):
            cached = cache / name
            if cached == destination or not cached.exists():
                continue
            data = cached.read_bytes()
            if hashlib.sha256(data).hexdigest() == expected:
                print(f"Verified and reused {root.name}/{name}")
                break
        else:
            url = (
                f"https://raw.githubusercontent.com/{REPOSITORY}/{commit}/"
                f"custom_components/llm_intents/{name}"
            )
            with urlopen(url, timeout=30) as response:
                data = response.read()
            if hashlib.sha256(data).hexdigest() != expected:
                raise RuntimeError(f"Tools for Assist source checksum mismatch: {name}")
            print(f"Fetched and verified Tools for Assist {name}")
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_bytes(data)


def main() -> None:
    """Fetch test copies only; never install or alter an upstream integration."""
    fetch_snapshot(COMMIT, FILES, DESTINATION)
    for commit, files, destination in RELEASE_SNAPSHOTS.values():
        fetch_snapshot(commit, files, destination)


if __name__ == "__main__":
    main()
