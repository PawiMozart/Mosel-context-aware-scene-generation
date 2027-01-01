"""Integration tests for Mosel's real pose library.

Run from the Mosel custom-node root:
    python -m unittest discover -s tests -v

These tests use the real JSON files in data/poses; they do not create fixtures.
"""
import unittest
from pathlib import Path

from mosel.library import PoseLibrary
from mosel.retrieval import PoseRequest, retrieve


PROJECT_ROOT = Path(__file__).resolve().parents[1]
POSE_DIRECTORY = PROJECT_ROOT / "data" / "poses"

EXPECTED_POSE_IDS = {
    "mosel_core:human_standing_neutral",
    "mosel_core:human_kneeling_prayer_profile",
    "mosel_core:human_lying_supine_rest",
    "mosel_core:human_wide_arm_dance_crouch",
    "mosel_core:human_seated_leaning_thoughtful",
}


class RealPoseRetrievalTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        if not POSE_DIRECTORY.is_dir():
            raise RuntimeError(
                f"Could not find the real pose directory: {POSE_DIRECTORY}"
            )
        cls.library = PoseLibrary(POSE_DIRECTORY)
        cls.library.load()
        cls.ids = {pose.pose_id for pose in cls.library.poses}

    def assert_selected(self, request, expected_id):
        result = retrieve(self.library, request)
        self.assertIsNotNone(
            result.selected,
            msg=f"No pose selected. Retrieval message: {result.message}",
        )
        self.assertEqual(result.selected.pose_id, expected_id, msg=result.message)
        return result

    def test_loads_the_five_expected_real_poses(self):
        self.assertEqual(self.ids, EXPECTED_POSE_IDS)

    def test_standing_neutral_retrieval(self):
        self.assert_selected(
            PoseRequest(category="standing", preferred_terms=("neutral", "baseline")),
            "mosel_core:human_standing_neutral",
        )

    def test_kneeling_prayer_profile_retrieval(self):
        self.assert_selected(
            PoseRequest(
                category="kneeling",
                preferred_terms=("praying pose", "profile", "clasped hands"),
                facing_direction="LEFT",
                head_orientation="LEFT",
                head_pitch=-45,
                head_pitch_tolerance=0,
            ),
            "mosel_core:human_kneeling_prayer_profile",
        )

    def test_lying_supine_retrieval(self):
        self.assert_selected(
            PoseRequest(
                category="lying",
                preferred_terms=("supine", "lying on back", "resting"),
            ),
            "mosel_core:human_lying_supine_rest",
        )

    def test_wide_arm_dance_crouch_retrieval(self):
        self.assert_selected(
            PoseRequest(
                category="crouching",
                preferred_terms=("dance", "dynamic", "arms outstretched"),
            ),
            "mosel_core:human_wide_arm_dance_crouch",
        )

    def test_seated_thoughtful_retrieval(self):
        self.assert_selected(
            PoseRequest(
                category="sitting",
                preferred_terms=("seated thinking", "chair", "thoughtful"),
            ),
            "mosel_core:human_seated_leaning_thoughtful",
        )

    def test_kneeling_orientation_rejects_other_poses(self):
        result = retrieve(
            self.library,
            PoseRequest(facing_direction="LEFT", head_orientation="LEFT", head_pitch=-45,
                        head_pitch_tolerance=0),
        )
        self.assertIsNotNone(result.selected)
        self.assertEqual(
            result.selected.pose_id,
            "mosel_core:human_kneeling_prayer_profile",
        )
        rejected_ids = {item.pose.pose_id for item in result.rejected}
        self.assertEqual(
            rejected_ids,
            EXPECTED_POSE_IDS - {"mosel_core:human_kneeling_prayer_profile"},
        )

    def test_impossible_request_returns_no_match(self):
        result = retrieve(
            self.library,
            PoseRequest(category="flying", required_tags=("wings",)),
        )
        self.assertIsNone(result.selected)
        self.assertEqual(len(result.candidates), 0)
        self.assertIn("No suitable pose", result.message)

    def test_real_library_results_are_deterministic(self):
        request = PoseRequest(
            preferred_terms=("resting", "casual", "dynamic"),
            limit=5,
        )
        first = retrieve(self.library, request)
        second = retrieve(self.library, request)
        self.assertEqual(
            [(item.pose.pose_id, item.score) for item in first.candidates],
            [(item.pose.pose_id, item.score) for item in second.candidates],
        )
        self.assertEqual(
            first.selected.pose_id if first.selected else None,
            second.selected.pose_id if second.selected else None,
        )


if __name__ == "__main__":
    unittest.main()
