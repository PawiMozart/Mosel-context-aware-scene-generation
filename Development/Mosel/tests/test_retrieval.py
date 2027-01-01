import json
import tempfile
import unittest
from pathlib import Path

from mosel.library import PoseLibrary, PoseLibraryError
from mosel.retrieval import PoseRequest, retrieve


def pose(pose_id, name, category, tags=(), aliases=(), description="", facing="FRONT", head="FRONT", pitch=0):
    return {
        "schema_version": "1.0",
        "metadata": {
            "id": pose_id,
            "name": name,
            "description": description or f"A {category} pose for testing.",
            "category": category,
            "tags": list(tags),
            "aliases": list(aliases),
        },
        "skeleton": {"id": "human", "version": "1.0"},
        "landmarks": [],
        "orientation": {
            "facing_direction": facing,
            "head_orientation": head,
            "head_pitch": pitch,
        },
    }


class RetrievalTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.directory = Path(self.temp.name)
        examples = [
            pose("mosel:standing", "Standing Neutral", "standing", ["standing", "neutral"], ["idle"]),
            pose("mosel:kneeling", "Kneeling Prayer Profile", "kneeling", ["kneeling", "prayer", "profile"], ["praying pose"], facing="LEFT", head="LEFT", pitch=-45),
            pose("mosel:lying", "Lying Supine Rest", "lying", ["lying", "supine", "resting"]),
            pose("mosel:crouch", "Wide-Arm Dance Crouch", "crouching", ["crouching", "dance", "dynamic"], ["hip hop crouch"]),
            pose("mosel:sitting", "Seated Leaning Thoughtful", "sitting", ["sitting", "chair", "thoughtful"], ["seated thinking"]),
        ]
        for index, item in enumerate(examples):
            (self.directory / f"{index}.json").write_text(json.dumps(item), encoding="utf-8")
        self.library = PoseLibrary(self.directory)
        self.library.load()

    def tearDown(self):
        self.temp.cleanup()

    def test_loads_all_entries(self):
        self.assertEqual(len(self.library.poses), 5)

    def test_exact_category_filter(self):
        result = retrieve(self.library, PoseRequest(category="kneeling"))
        self.assertEqual(result.selected.pose_id, "mosel:kneeling")
        self.assertEqual(len(result.candidates), 1)

    def test_alias_and_tag_preference(self):
        result = retrieve(self.library, PoseRequest(preferred_terms=("praying pose", "profile")))
        self.assertEqual(result.selected.pose_id, "mosel:kneeling")
        self.assertEqual(result.candidates[0].score, 2.0)

    def test_required_tag_is_hard_constraint(self):
        result = retrieve(self.library, PoseRequest(required_tags=("chair",)))
        self.assertEqual(result.selected.pose_id, "mosel:sitting")
        self.assertEqual(len(result.candidates), 1)

    def test_exclusion_removes_candidate(self):
        result = retrieve(self.library, PoseRequest(excluded_terms=("prayer",)))
        self.assertNotIn("mosel:kneeling", [item.pose.pose_id for item in result.candidates])
        self.assertTrue(any("excluded term" in item.rejected_reason for item in result.rejected))

    def test_orientation_filter(self):
        result = retrieve(self.library, PoseRequest(facing_direction="LEFT", head_pitch=-45, head_pitch_tolerance=0))
        self.assertEqual(result.selected.pose_id, "mosel:kneeling")

    def test_no_match_is_explicit(self):
        result = retrieve(self.library, PoseRequest(category="flying"))
        self.assertIsNone(result.selected)
        self.assertIn("No suitable pose", result.message)

    def test_tie_break_is_deterministic(self):
        request = PoseRequest(preferred_terms=("baseline",))
        first = retrieve(self.library, request)
        second = retrieve(self.library, request)
        self.assertEqual(first.selected.pose_id, second.selected.pose_id)

    def test_duplicate_ids_are_rejected(self):
        duplicate = pose("mosel:standing", "Duplicate", "standing")
        (self.directory / "duplicate.json").write_text(json.dumps(duplicate), encoding="utf-8")
        with self.assertRaises(PoseLibraryError):
            self.library.load()


if __name__ == "__main__":
    unittest.main()
