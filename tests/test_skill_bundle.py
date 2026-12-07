"""Validation tests for the dashboard-design skill bundle."""

from pathlib import Path
import re
import unittest

REPO_ROOT = Path(__file__).resolve().parent.parent
SKILL_DIR = REPO_ROOT / "skills" / "dashboard-design"

REQUIRED_ASSETS = (
    "assets/logo.svg",
    "assets/logo-mark.svg",
    "assets/impeccable-badge.svg",
    "assets/header-accent.svg",
    "assets/empty-state.svg",
    "assets/icons.svg",
)

REQUIRED_DOCS_ASSETS = (
    "docs/assets/hero-banner.svg",
    "docs/assets/workflow-xyz.svg",
    "docs/assets/assets-preview.svg",
    "docs/assets/impeccable-logo.svg",
)


class SkillBundleTests(unittest.TestCase):
    """Verify required files, skill metadata, inline SVG assets, and portability."""

    def test_required_skill_files_exist(self) -> None:
        """Ensure declarative skill files and all bundled SVG assets are present."""
        for rel_path in ("SKILL.md", "DOMAIN.md", "DESIGN.md", *REQUIRED_ASSETS):
            self.assertTrue((SKILL_DIR / rel_path).is_file(), f"Missing {rel_path}")
        for rel_path in REQUIRED_DOCS_ASSETS:
            self.assertTrue((REPO_ROOT / rel_path).is_file(), f"Missing {rel_path}")

    def test_assets_are_valid_inline_svgs(self) -> None:
        """Ensure every bundled SVG is a lightweight inline vector without external or raster embeds."""
        svg_paths = [SKILL_DIR / rel for rel in REQUIRED_ASSETS] + [
            REPO_ROOT / rel for rel in REQUIRED_DOCS_ASSETS
        ]
        for path in svg_paths:
            svg = path.read_text(encoding="utf-8").strip()
            self.assertTrue(svg.startswith("<svg"), f"{path.name} must start with <svg")
            self.assertIn("viewBox=", svg, f"{path.name} missing viewBox")
            self.assertNotIn("data:image/", svg, f"{path.name} embeds raster image")
            self.assertNotRegex(
                svg,
                r'(?:href|src)=["\']https?://',
                f"{path.name} references external URL",
            )

    def test_skill_frontmatter_and_stages(self) -> None:
        """Ensure SKILL.md defines YAML frontmatter and the X -> Y -> Z workflow stages."""
        content = (SKILL_DIR / "SKILL.md").read_text(encoding="utf-8")
        self.assertTrue(content.startswith("---\n"))
        self.assertIn("name: dashboard-design", content)
        for marker in ("Stage X", "Stage Y", "Stage Z", "DOMAIN.md", "DESIGN.md"):
            self.assertIn(marker, content)

    def test_no_local_machine_paths(self) -> None:
        """Ensure no absolute workstation paths leak into tracked files."""
        local_path = re.compile(r"(/Users/|/home/|/usr/local/|C:\\\\Users\\\\)")
        for path in REPO_ROOT.rglob("*"):
            if not path.is_file():
                continue
            if any(part in {".git", "dist", "__pycache__"} for part in path.parts):
                continue
            if path.resolve() == Path(__file__).resolve():
                continue
            if (
                path.suffix in {".md", ".svg", ".py", ".yaml", ".yml", ".json"}
                or path.name == "Makefile"
            ):
                match = local_path.search(path.read_text(encoding="utf-8"))
                self.assertIsNone(
                    match,
                    f"Local workstation path '{match.group(0) if match else ''}' in {path}",
                )


if __name__ == "__main__":
    unittest.main()
