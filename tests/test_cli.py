import contextlib
import io
from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest import mock

from serverctl.cli import main


class CliTests(unittest.TestCase):
    def setUp(self):
        self.directory = tempfile.TemporaryDirectory()
        self.addCleanup(self.directory.cleanup)
        self.compose_file = Path(self.directory.name) / "compose.yaml"
        self.compose_file.write_text("services: {}\n", encoding="utf-8")

    @mock.patch("serverctl.cli.subprocess.run")
    def test_commands_forward_to_compose(self, run):
        run.return_value = subprocess.CompletedProcess([], 0)
        for args, expected in (
            (["up"], ["up", "-d"]),
            (["down"], ["down"]),
            (["status"], ["ps"]),
            (["logs"], ["logs"]),
            (["logs", "--follow"], ["logs", "--follow"]),
        ):
            with self.subTest(args=args):
                self.assertEqual(main(["-f", str(self.compose_file), *args]), 0)
                run.assert_called_with(
                    ["docker", "compose", "--file", str(self.compose_file), *expected],
                    check=False,
                )

    @mock.patch("serverctl.cli.subprocess.run")
    def test_failure_is_propagated(self, run):
        run.return_value = subprocess.CompletedProcess([], 17)
        self.assertEqual(main(["-f", str(self.compose_file), "up"]), 17)

    @mock.patch("serverctl.cli.subprocess.run", side_effect=FileNotFoundError("docker"))
    def test_missing_docker_is_reported(self, run):
        with contextlib.redirect_stderr(io.StringIO()) as stderr:
            self.assertEqual(main(["-f", str(self.compose_file), "status"]), 1)
        self.assertIn("unable to run Docker Compose", stderr.getvalue())

    @mock.patch("serverctl.cli.subprocess.run")
    def test_missing_compose_file_is_rejected(self, run):
        with contextlib.redirect_stderr(io.StringIO()) as stderr:
            with self.assertRaises(SystemExit) as exit_context:
                main(["-f", str(self.compose_file.parent / "missing.yaml"), "up"])
        self.assertEqual(exit_context.exception.code, 2)
        self.assertIn("Compose file does not exist", stderr.getvalue())
        run.assert_not_called()


if __name__ == "__main__":
    unittest.main()
