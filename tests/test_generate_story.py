
import json
import tempfile
import unittest
from pathlib import Path

import generate_story as app


class StoryPackageTests(unittest.TestCase):
    def setUp(self):
        self.story = app.normalize_story(app.SAMPLE_STORY)
        self.temp = tempfile.TemporaryDirectory()
        self.out = Path(self.temp.name)

    def tearDown(self):
        self.temp.cleanup()

    def test_sample_normalizes_to_six_scenes(self):
        self.assertEqual(len(self.story["scenes"]), 6)
        self.assertEqual(len(self.story["image_prompts"]), 6)
        self.assertEqual(len(self.story["video_prompts"]), 6)

    def test_invalid_scene_count_is_rejected(self):
        bad = dict(app.SAMPLE_STORY, scenes=["one"])
        with self.assertRaises(ValueError):
            app.normalize_story(bad)

    def test_package_files_are_created(self):
        archive = app.write_package(self.story, "test", self.out)
        expected = {
            "story.json",
            "production_package.md",
            "telugu_narration.txt",
            "subtitles.srt",
            "thumbnail_prompt.txt",
            "seo.txt",
            "dream-ai-now-level2-package.zip",
        }
        self.assertTrue(
            expected.issubset({p.name for p in self.out.iterdir()})
        )
        payload = json.loads(
            (self.out / "story.json").read_text(encoding="utf-8")
        )
        self.assertEqual(len(payload["scenes"]), 6)
        self.assertTrue(archive.exists())
        srt = (self.out / "subtitles.srt").read_text(encoding="utf-8")
        self.assertIn("00:00:00,000 --> 00:00:05,000", srt)


if __name__ == "__main__":
    unittest.main()
