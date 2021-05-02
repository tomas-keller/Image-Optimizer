from pathlib import Path

from picsqueeze.files import iter_image_files


def test_iter_image_files_filters_known_extensions(tmp_path: Path):
    img1 = tmp_path / "photo.jpg"
    img2 = tmp_path / "icon.png"
    txt = tmp_path / "notes.txt"

    img1.write_bytes(b"fake")
    img2.write_bytes(b"fake")
    txt.write_text("nope")

    paths = list(iter_image_files(tmp_path))
    assert img1 in paths
    assert img2 in paths
    assert txt not in paths

